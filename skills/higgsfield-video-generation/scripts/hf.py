#!/usr/bin/env python3
"""Generate AI video and images with the Higgsfield API from Claude Code.

Every command prints one JSON object on stdout for the agent and progress on
stderr. Only the standard library is used.

    hf.py estimate ENDPOINT --body JSON         free price check
    hf.py generate ENDPOINT --body JSON --max-cost USD
    hf.py upload FILE                           public URL for a local file
    hf.py status REQUEST_ID
    hf.py wait REQUEST_ID                       poll and download the result
    hf.py cancel REQUEST_ID                     refunded while still queued
    hf.py spent                                 totals from the ledger

--body takes a JSON object or @path/to/body.json. A local path in any *_url or
*_urls field is uploaded first and replaced with its public URL.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import mimetypes
import os
import re
import sys
import uuid
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from higgsfield_client import HiggsfieldClient, HiggsfieldError, load_credentials, output_urls  # noqa: E402

UPLOAD_TYPES = {
    "image/jpeg", "image/jpg", "image/png", "image/webp", "image/gif",
    "audio/wav", "audio/x-wav", "video/mp4",
}
LEDGER = "ledger.jsonl"


def log(text: str) -> None:
    print(text, file=sys.stderr, flush=True)


def emit(obj: dict) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def out_dir(args) -> Path:
    path = Path(args.out or os.environ.get("HF_OUTPUT_DIR") or "higgsfield-outputs")
    path.mkdir(parents=True, exist_ok=True)
    return path


def record(folder: Path, entry: dict) -> None:
    entry = {"time": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), **entry}
    with open(folder / LEDGER, "a", encoding="utf-8") as ledger:
        ledger.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_body(text: str) -> dict:
    if text.startswith("@"):
        text = Path(text[1:]).read_text(encoding="utf-8")
    body = json.loads(text)
    if not isinstance(body, dict):
        raise HiggsfieldError("--body must be a JSON object.")
    return body


def _is_local(value) -> bool:
    return isinstance(value, str) and urlparse(value).scheme not in ("http", "https") and Path(value).expanduser().is_file()


def upload_file(client: HiggsfieldClient, path: str) -> str:
    file = Path(path).expanduser()
    content_type = mimetypes.guess_type(file.name)[0] or ""
    if content_type not in UPLOAD_TYPES:
        raise HiggsfieldError(
            f"{file.name}: Higgsfield accepts JPEG, PNG, WebP, GIF, WAV and MP4 uploads, not {content_type or 'this type'}."
        )
    log(f"Uploading {file.name} ({file.stat().st_size // 1024} KB)…")
    return client.upload(file.read_bytes(), content_type)


def upload_local_files(client: HiggsfieldClient, body: dict) -> dict:
    """Replace local paths in *_url and *_urls fields with uploaded public URLs."""
    cache: dict[str, str] = {}

    def resolve(value):
        if _is_local(value):
            if value not in cache:
                cache[value] = upload_file(client, value)
            return cache[value]
        return value

    result = {}
    for key, value in body.items():
        if key.endswith("_urls") and isinstance(value, list):
            result[key] = [resolve(v) for v in value]
        elif key.endswith("_url"):
            result[key] = resolve(value)
        else:
            result[key] = value
    return result


def slug(endpoint: str) -> str:
    return re.sub(r"[^a-z0-9.]+", "-", endpoint.lower()).strip("-")[:60]


def download_all(client: HiggsfieldClient, answer: dict, folder: Path, name: str) -> list[str]:
    files = []
    for n, url in enumerate(output_urls(answer), start=1):
        suffix = Path(urlparse(url).path).suffix or ".bin"
        path = folder / (f"{name}{suffix}" if n == 1 else f"{name}_{n}{suffix}")
        client.download(url, path)
        files.append(str(path))
        log(f"Saved {path}")
    return files


def finish(client: HiggsfieldClient, request_id: str, folder: Path, endpoint: str = "", cost=None) -> dict:
    def on_status(state: str, elapsed: float) -> None:
        log(f"{state} · {int(elapsed)} s")

    try:
        answer = client.wait(request_id, on_status=on_status)
    except HiggsfieldError as err:
        record(folder, {"event": "failed", "request_id": request_id, "error": str(err)})
        raise
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    name = f"{stamp}_{slug(endpoint) if endpoint else 'higgsfield'}_{request_id[:8]}"
    files = download_all(client, answer, folder, name)
    record(folder, {"event": "completed", "request_id": request_id, "endpoint": endpoint, "usd": cost, "files": files})
    return {"status": "completed", "request_id": request_id, "files": files, "urls": output_urls(answer), "usd": cost}


# --- commands ----------------------------------------------------------------


def cmd_estimate(client, args) -> dict:
    body = upload_local_files(client, read_body(args.body))
    usd = client.estimate(args.endpoint, body)
    return {"endpoint": args.endpoint, "usd": usd, "body": body}


def cmd_generate(client, args) -> dict:
    folder = out_dir(args)
    body = upload_local_files(client, read_body(args.body))
    usd = client.estimate(args.endpoint, body)
    if usd > args.max_cost:
        return {
            "status": "over_max_cost",
            "usd": usd,
            "max_cost": args.max_cost,
            "message": f"This run costs ${usd:.4f}, above --max-cost ${args.max_cost:.2f}. Nothing was submitted or charged.",
        }
    key = args.idempotency_key or str(uuid.uuid4())
    log(f"Price ${usd:.4f}. Submitting {args.endpoint}…")
    request_id = client.submit(args.endpoint, body, idempotency_key=key)
    record(folder, {"event": "submitted", "request_id": request_id, "endpoint": args.endpoint, "usd": usd,
                    "idempotency_key": key, "body": body})
    log(f"Request {request_id} (Idempotency-Key {key})")
    if args.no_wait:
        return {"status": "submitted", "request_id": request_id, "usd": usd, "idempotency_key": key}
    return finish(client, request_id, folder, args.endpoint, usd)


def cmd_upload(client, args) -> dict:
    return {"file": args.file, "url": upload_file(client, args.file)}


def cmd_status(client, args) -> dict:
    return client.status(args.request_id)


def cmd_wait(client, args) -> dict:
    return finish(client, args.request_id, out_dir(args))


def cmd_cancel(client, args) -> dict:
    canceled = client.cancel(args.request_id)
    if canceled:
        record(out_dir(args), {"event": "canceled", "request_id": args.request_id})
    return {
        "request_id": args.request_id,
        "canceled": canceled,
        "message": "Canceled and refunded." if canceled else "Already running, so it can't be canceled. Higgsfield charges only if it completes.",
    }


def cmd_spent(_client, args) -> dict:
    ledger = out_dir(args) / LEDGER
    priced: dict[str, float] = {}
    done: set[str] = set()
    if ledger.is_file():
        for line in ledger.read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            rid = entry.get("request_id")
            if entry.get("event") == "submitted":
                priced[rid] = float(entry.get("usd") or 0)
            elif entry.get("event") == "completed":
                done.add(rid)
    completed = sum(priced.get(rid, 0) for rid in done)
    return {
        "ledger": str(ledger),
        "requests": len(priced),
        "completed": len(done),
        "completed_usd": round(completed, 4),
        "note": "Estimated prices. Failed, moderated and canceled requests are not charged.",
    }


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="hf.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", help="Folder for results and ledger.jsonl (default: ./higgsfield-outputs or $HF_OUTPUT_DIR).")
    sub = p.add_subparsers(dest="command", required=True)

    e = sub.add_parser("estimate", help="Exact price of a request. Free.")
    e.add_argument("endpoint")
    e.add_argument("--body", required=True)

    g = sub.add_parser("generate", help="Estimate, check --max-cost, submit, wait and download.")
    g.add_argument("endpoint")
    g.add_argument("--body", required=True)
    g.add_argument("--max-cost", type=float, required=True, help="Most you agree to pay in USD for this run.")
    g.add_argument("--idempotency-key", help="Reuse the key printed by an earlier attempt to retry it without paying twice.")
    g.add_argument("--no-wait", action="store_true", help="Return right after submit; use `wait` later.")

    u = sub.add_parser("upload", help="Upload a local file and print its public URL.")
    u.add_argument("file")
    for name, text in (("status", "Current status of a request."),
                       ("wait", "Wait for a request and download its result."),
                       ("cancel", "Cancel a request while it is still queued.")):
        s = sub.add_parser(name, help=text)
        s.add_argument("request_id")
    sub.add_parser("spent", help="Totals from ledger.jsonl.")
    return p


COMMANDS = {
    "estimate": cmd_estimate, "generate": cmd_generate, "upload": cmd_upload, "status": cmd_status,
    "wait": cmd_wait, "cancel": cmd_cancel, "spent": cmd_spent,
}


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        client = None if args.command == "spent" else HiggsfieldClient(load_credentials())
        result = COMMANDS[args.command](client, args)
        emit(result)
        return 2 if result.get("status") == "over_max_cost" else 0
    except (HiggsfieldError, InterruptedError, OSError, ValueError) as err:
        emit({"status": "error", "error": str(err)})
        return 1


if __name__ == "__main__":
    sys.exit(main())
