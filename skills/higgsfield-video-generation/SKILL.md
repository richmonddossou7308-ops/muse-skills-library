---
name: higgsfield-video-generation
description: Generate AI videos and images from Claude Code with the Higgsfield API, using Seedance 2.5, Kling 4.0, Genjutsu motion transfer, Wan, MiniMax Hailuo, Grok Imagine and 80+ other models. Checks the exact price before every run, never spends above a cap, retries without paying twice, and saves results with a cost ledger. Use when the user asks to generate, render or make a video, clip, animation or image, animate a photo, swap a character into a video, extend or edit a clip, or check what a Higgsfield generation costs.
license: MIT
---

# Generate video with the Higgsfield API

`scripts/hf.py` calls the Higgsfield REST API with the user's own key and prints one JSON object per command. It needs Python 3.9+ and nothing else.

Read as needed:
- [`references/recipes.md`](references/recipes.md): bodies for Seedance 2.5, Kling 4.0, Genjutsu, Kling motion control and images, with prices and a model picker.
- [`references/models.md`](references/models.md): all 84 REST endpoints with their fields.

## Key

The script reads `HF_KEY=KEY_ID:KEY_SECRET`, or `HF_API_KEY` with `HF_API_SECRET`, or the file `~/.config/higgsfield/key`. If it reports no key, ask the user to create one under API keys at https://console.higgsfield.ai and to run, in their own terminal:

```bash
mkdir -p ~/.config/higgsfield && pbpaste > ~/.config/higgsfield/key && chmod 600 ~/.config/higgsfield/key
```

(copying `KEY_ID:KEY_SECRET` first; on Linux, write the file with an editor). Never ask the user to paste the key into the chat, and never put it on a command line.

## Workflow

1. **Pick the model and write the body.** Use the recipes. For a good prompt, the `higgsfield-seedance-prompt-skill` skill helps if it is installed. Local files can go straight into `*_url` / `*_urls` fields; the script uploads them (JPEG, PNG, WebP, GIF, WAV, MP4).
2. **Price it.** This is free:
   ```bash
   python3 scripts/hf.py estimate bytedance/seedance-2.5/text-to-video --body '{"prompt": "…", "duration": 5, "resolution": "720p", "aspect_ratio": "16:9", "generate_audio": true}'
   ```
   Tell the user the `usd` amount. Get their OK before the first paid run in a conversation, and whenever a run costs more than they agreed to.
3. **Generate** with a cap:
   ```bash
   python3 scripts/hf.py generate bytedance/seedance-2.5/text-to-video --body @body.json --max-cost 2
   ```
   The script asks `/estimate` again and stops, unpaid, with `"status": "over_max_cost"` (exit code 2) when the price is above `--max-cost`. Then it submits with an `Idempotency-Key`, polls, and downloads every result to `./higgsfield-outputs/` (`--out DIR` before the command changes it). It records each step in `higgsfield-outputs/ledger.jsonl`.
4. **Show the result**: the paths in `files`, and the price.

Generations take from 30 seconds to several minutes. Run `generate` in the background when the tool has a short timeout, or pass `--no-wait` and later run `hf.py wait REQUEST_ID`.

## Other commands

| Command | Use |
|---|---|
| `hf.py upload FILE` | Public URL for a local file (kept 7 days) |
| `hf.py status REQUEST_ID` | Current state |
| `hf.py wait REQUEST_ID` | Wait and download a request submitted earlier |
| `hf.py cancel REQUEST_ID` | Cancel while queued; a canceled request is refunded |
| `hf.py spent` | Requests and estimated USD from the ledger |

## Money rules

- Never submit without an estimate the user has seen, unless they set a budget for the session; then keep `--max-cost` within it.
- Retrying a failed submit: pass the same `--idempotency-key` printed by the first attempt with the same body. A new key can pay twice.
- Failed and moderated (`nsfw`) requests are not charged. A queue-full `429` is retried by the script with the same key.
- Draft cheap first (Kling 4.0 Flash, or 480p), then rerun the keeper at full quality.

## Errors

| Error | Meaning |
|---|---|
| 401, or `api_key_expired` | Wrong or expired key |
| 403 | Balance is empty; top up at console.higgsfield.ai |
| 422 / 400 with a field name | Fix that field; check the model page linked in `models.md` |
| 423 / 503 | Model blocked or not ready; try later or pick another |
| `nsfw` | Rejected by moderation; reword the prompt or change the image |

Results stay on Higgsfield's CDN for 7 days; the script downloads them right away.
