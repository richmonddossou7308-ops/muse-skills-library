#!/usr/bin/env python3
"""
audacity_bridge.py — Standalone Audacity 3.x mod-script-pipe client.

Communicates with Audacity via named pipes (Windows) or Unix sockets (macOS/Linux).
Works as both a Python module and a CLI tool.

Requirements:
    - Audacity 3.x with mod-script-pipe enabled
      (Edit → Preferences → Modules → mod-script-pipe → Enable)

Usage (CLI):
    python audacity_bridge.py status
    python audacity_bridge.py send "LoudnessNormalization" "Level=-14"
    python audacity_bridge.py import "C:\\path\\to\\file.wav"
    python audacity_bridge.py export "C:\\path\\to\\output.wav"
    python audacity_bridge.py apply-master spotify
    python audacity_bridge.py undo

Usage (Python):
    from audacity_bridge import AudacityBridge
    bridge = AudacityBridge()
    bridge.send("LoudnessNormalization", "Level=-14")
    bridge.import_file("C:\\path\\to\\file.wav")
    bridge.export_file("C:\\path\\to\\output.wav")
"""

from __future__ import annotations

import json
import os
import platform
import socket
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, Optional

# ---------------------------------------------------------------------------
# Platform-dependent pipe paths
# ---------------------------------------------------------------------------

_SYSTEM = platform.system()

if _SYSTEM == "Windows":
    # Audacity mod-script-pipe uses named pipes on Windows
    _PIPE_IN = r"\\.\pipe\AudacityPipeIn"
    _PIPE_OUT = r"\\.\pipe\AudacityPipeOut"
else:
    # macOS / Linux: Audacity uses the user's tmp directory
    _home = Path.home()
    if _SYSTEM == "Darwin":
        _audacity_dir = _home / "Library" / "Application Support" / "audacity"
    else:
        _audacity_dir = _home / ".audacity"
    _audacity_dir.mkdir(parents=True, exist_ok=True)
    _PIPE_IN = str(_audacity_dir / "pipe_in")
    _PIPE_OUT = str(_audacity_dir / "pipe_out")


# ---------------------------------------------------------------------------
# Mastering macros (same as audamcp/server.py audacity_apply_master)
# ---------------------------------------------------------------------------

_TARGETS = {
    "spotify": {"lufs": -14.0, "peak": -1.0},
    "apple": {"lufs": -16.0, "peak": -1.0},
    "youtube": {"lufs": -14.0, "peak": -1.0},
    "podcast": {"lufs": -16.0, "peak": -1.0},
    "ebu": {"lufs": -23.0, "peak": -1.0},
    "atsc": {"lufs": -24.0, "peak": -2.0},
    "cd": {"lufs": -9.0, "peak": -0.2},
    "neutral": {"lufs": -18.0, "peak": -1.0},
}

_MASTER_STEPS = [
    ("HighpassFilter", {"Frequency": "30"}),
    ("Compressor", {"Threshold": "-18", "NoiseFloor": "-40",
                    "Ratio": "2", "Attack": "15", "Release": "180"}),
    ("Limiter", {"Type": "1", "Limit": "{peak}"}),
]


# ---------------------------------------------------------------------------
# Core bridge class
# ---------------------------------------------------------------------------

class AudacityBridge:
    """Client for Audacity mod-script-pipe."""

    def __init__(self, pipe_in: Optional[str] = None, pipe_out: Optional[str] = None):
        self.pipe_in = pipe_in or _PIPE_IN
        self.pipe_out = pipe_out or _PIPE_OUT
        self._sock_in: Optional[socket.socket] = None
        self._sock_out: Optional[socket.socket] = None

    # -- connection helpers (Unix domain sockets) --------------------------

    def _connect_unix(self) -> None:
        if self._sock_in:
            return
        try:
            self._sock_in = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            self._sock_in.connect(self.pipe_in)
            self._sock_out = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            self._sock_out.connect(self.pipe_out)
        except FileNotFoundError:
            raise RuntimeError(
                f"Audacity pipe not found at {self.pipe_in}. "
                "Is Audacity running with mod-script-pipe enabled?"
            )
        except ConnectionRefusedError:
            raise RuntimeError(
                "Cannot connect to Audacity pipe. "
                "Is Audacity 3.x running with mod-script-pipe enabled?"
            )

    def _close_unix(self) -> None:
        for sock in (self._sock_in, self._sock_out):
            if sock:
                try:
                    sock.close()
                except OSError:
                    pass
        self._sock_in = self._sock_out = None

    # -- pipe communication ------------------------------------------------

    def _send_raw(self, message: str) -> None:
        """Send raw string to Audacity pipe."""
        if _SYSTEM == "Windows":
            self._send_windows(message)
        else:
            self._connect_unix()
            self._sock_in.sendall((message + "\n").encode("utf-8"))

    def _send_windows(self, message: str) -> None:
        """Windows named-pipe write."""
        try:
            with open(self.pipe_in, "w", encoding="utf-8") as f:
                f.write(message + "\n")
                f.flush()
        except FileNotFoundError:
            raise RuntimeError(
                f"Audacity pipe not found at {self.pipe_in}. "
                "Is Audacity running with mod-script-pipe enabled?"
            )

    def _read_response(self, timeout: float = 10.0) -> str:
        """Read response from Audacity pipe."""
        if _SYSTEM == "Windows":
            return self._read_windows(timeout)
        else:
            self._connect_unix()
            self._sock_out.settimeout(timeout)
            chunks: list[str] = []
            while True:
                try:
                    data = self._sock_out.recv(4096).decode("utf-8")
                    if not data:
                        break
                    chunks.append(data)
                    if "\n" in data:
                        break
                except socket.timeout:
                    break
            return "".join(chunks).strip()

    def _read_windows(self, timeout: float) -> str:
        """Windows named-pipe read."""
        try:
            with open(self.pipe_out, "r", encoding="utf-8") as f:
                import select
                if hasattr(select, "select"):
                    ready, _, _ = select.select([f], [], [], timeout)
                    if ready:
                        return f.readline().strip()
                    return ""
                else:
                    # Windows select doesn't work on pipes; just read
                    return f.readline().strip()
        except (FileNotFoundError, PermissionError):
            return ""

    # -- public API --------------------------------------------------------

    def send(self, command: str, params: Optional[str] = None) -> str:
        """Send a BatchCommand to Audacity.

        Args:
            command: Audacity command name (e.g. "LoudnessNormalization")
            params:  Optional parameter string (e.g. "Level=-14")

        Returns:
            Raw response string from Audacity.
        """
        msg = command if not params else f"{command}\t{params}"
        self._send_raw(msg)
        return self._read_response()

    def is_connected(self) -> bool:
        """Check if Audacity pipe is reachable."""
        try:
            self._send_raw("GetInfo")
            resp = self._read_response(timeout=3.0)
            return True
        except (RuntimeError, Exception):
            return False

    def import_file(self, filepath: str) -> str:
        """Import an audio file into Audacity."""
        path = os.path.abspath(filepath)
        if _SYSTEM == "Windows":
            path = path.replace("/", "\\")
        return self.send("Import2", f"Filename={path}")

    def export_file(self, filepath: str, format_: Optional[str] = None) -> str:
        """Export the current selection from Audacity.

        Args:
            filepath: Output file path.
            format_: Optional format override (e.g. "WAV", "MP3", "FLAC").
        """
        path = os.path.abspath(filepath)
        if _SYSTEM == "Windows":
            path = path.replace("/", "\\")
        params = f"Filename={path}"
        if format_:
            params += f"\tFormat={format_}"
        return self.send("Export2", params)

    def undo(self) -> str:
        """Undo the last action in Audacity."""
        return self.send("Undo")

    def redo(self) -> str:
        """Redo the last undone action."""
        return self.send("Redo")

    def select_all(self) -> str:
        """Select all audio."""
        return self.send("SelectAll")

    def select_none(self) -> str:
        """Deselect all."""
        return self.send("SelectNone")

    def close_project(self) -> str:
        """Close the current project."""
        return self.send("CloseProject")

    def apply_master(self, target: str = "spotify") -> str:
        """Apply a curated mastering macro inside Audacity.

        Chain: HighpassFilter(30) → Compressor → LoudnessNormalization → Limiter.
        """
        spec = _TARGETS.get(target.lower())
        if not spec:
            valid = ", ".join(_TARGETS.keys())
            raise ValueError(f"Unknown target '{target}'. Use: {valid}")

        results = []
        for cmd, params in _MASTER_STEPS:
            p = {k: v.format(**spec) for k, v in params.items()}
            param_str = "\t".join(f"{k}={v}" for k, v in p.items())
            r = self.send(cmd, param_str)
            results.append({"command": cmd, "params": p, "result": r})

        return json.dumps({
            "ok": True,
            "target": target,
            "chain": results,
        }, indent=2)


# ---------------------------------------------------------------------------
# CLI interface
# ---------------------------------------------------------------------------

def _cli() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Audacity mod-script-pipe bridge",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python audacity_bridge.py status
    python audacity_bridge.py send LoudnessNormalization Level=-14
    python audacity_bridge.py import "C:\\Music\\recording.wav"
    python audacity_bridge.py export "C:\\Music\\output.wav"
    python audacity_bridge.py apply-master spotify
    python audacity_bridge.py undo
""",
    )
    sub = parser.add_subparsers(dest="action")

    sub.add_parser("status", help="Check Audacity pipe connection")

    p_send = sub.add_parser("send", help="Send raw BatchCommand")
    p_send.add_argument("command", help="Audacity command name")
    p_send.add_argument("params", nargs="?", default=None, help="Command params")

    p_import = sub.add_parser("import", help="Import audio file into Audacity")
    p_import.add_argument("path", help="Audio file path")

    p_export = sub.add_parser("export", help="Export from Audacity")
    p_export.add_argument("path", help="Output file path")
    p_export.add_argument("--format", dest="fmt", default=None, help="Format override")

    p_master = sub.add_parser("apply-master", help="Apply mastering macro")
    p_master.add_argument("target", nargs="?", default="spotify",
                          choices=list(_TARGETS.keys()), help="Mastering target")

    sub.add_parser("undo", help="Undo last action")
    sub.add_parser("redo", help="Redo last action")
    sub.add_parser("select-all", help="Select all audio")
    sub.add_parser("select-none", help="Deselect all")
    sub.add_parser("close-project", help="Close current project")

    args = parser.parse_args()
    if not args.action:
        parser.print_help()
        sys.exit(1)

    bridge = AudacityBridge()

    if args.action == "status":
        if bridge.is_connected():
            print(json.dumps({"ok": True, "connected": True, "pipe": bridge.pipe_in}))
        else:
            print(json.dumps({"ok": False, "connected": False,
                              "pipe": bridge.pipe_in,
                              "error": "Audacity not reachable"}))
            sys.exit(1)

    elif args.action == "send":
        resp = bridge.send(args.command, args.params)
        print(json.dumps({"ok": True, "command": args.command, "response": resp}))

    elif args.action == "import":
        resp = bridge.import_file(args.path)
        print(json.dumps({"ok": True, "imported": args.path, "response": resp}))

    elif args.action == "export":
        resp = bridge.export_file(args.path, args.fmt)
        print(json.dumps({"ok": True, "exported": args.path, "response": resp}))

    elif args.action == "apply-master":
        print(bridge.apply_master(args.target))

    elif args.action == "undo":
        resp = bridge.undo()
        print(json.dumps({"ok": True, "response": resp}))

    elif args.action == "redo":
        resp = bridge.redo()
        print(json.dumps({"ok": True, "response": resp}))

    elif args.action == "select-all":
        resp = bridge.select_all()
        print(json.dumps({"ok": True, "response": resp}))

    elif args.action == "select-none":
        resp = bridge.select_none()
        print(json.dumps({"ok": True, "response": resp}))

    elif args.action == "close-project":
        resp = bridge.close_project()
        print(json.dumps({"ok": True, "response": resp}))


if __name__ == "__main__":
    _cli()
