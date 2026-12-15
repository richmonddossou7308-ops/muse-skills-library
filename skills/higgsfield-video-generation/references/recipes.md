# Request recipes

Ready bodies for the common jobs. Local paths in `*_url` and `*_urls` fields are uploaded by `hf.py` first. Every body is checked with `hf.py estimate` before it is sent.

List prices below are Higgsfield's per-second rates before discounts (2026-11-19). `/estimate` gives the exact price for the account, so it is the number to show the user.

## Seedance 2.5 (ByteDance)

Text to video, 4–30 s, generated audio. 720p ≈ $0.26/s, 1080p ≈ $0.65/s, 480p ≈ $0.12/s.

```json
{"prompt": "…", "duration": 5, "resolution": "720p", "aspect_ratio": "16:9", "generate_audio": true}
```
`bytedance/seedance-2.5/text-to-video`

Image to video (start frame, optional end frame). No `aspect_ratio`: the frame follows the image.

```json
{"image_url": "start.png", "end_image_url": "end.png", "prompt": "…", "duration": 5, "resolution": "720p", "generate_audio": true}
```
`bytedance/seedance-2.5/image-to-video`

References (images and videos, at least one array; name them `@Image1`, `@Video1` in the prompt):

```json
{"prompt": "…", "image_urls": ["hero.png"], "video_urls": ["motion.mp4"], "duration": 8, "resolution": "720p", "aspect_ratio": "9:16"}
```
`bytedance/seedance-2.5/reference-to-video`

Edit a clip (`video-edit`: `prompt`*, `video_url`*, `image_urls`, `resolution`, `generate_audio`; output as long as the source) and extend one (`video-extend`: the same plus `duration` 4–30, the new part). A source video is billed too, so these cost more per second than text to video.

Seedance schemas refuse unknown keys and empty arrays: leave out what is empty.

## Kling 4.0

Text to video 3–30 s, 720p ≈ $0.157/s, 1080p ≈ $0.235/s:

```json
{"prompt": "…", "duration": 5, "resolution": "1080p", "aspect_ratio": "16:9"}
```
`kling-video/v4.0/text-to-video`

Image to video: `{"image_url": "start.png", "end_image_url": "end.png", "prompt": "…", "duration": 5, "resolution": "1080p"}` on `kling-video/v4.0/image-to-video`.

References: `image_urls` (≤10) and `video_urls` (≤5) named `@image_1`, `@video_1` in the prompt, on `kling-video/v4.0/reference-to-video`.

Kling 4.0 Flash (`kling-video/v4.0-flash/...`) is the cheap draft: 720p only, 3–20 s, ≈ $0.094/s.

## Genjutsu motion transfer (character swap)

Puts the people from 1–8 reference images into a source video's motion. The source must be at least 4 s.

```json
{"video_url": "dance.mp4", "image_urls": ["me.png"], "prompt": "", "resolution": "720p"}
```

- `higgsfield/genjutsu/motion-transfer/v1.0`: up to 30 s of source, billed per second of source (720p ≈ $0.34/s).
- `higgsfield/genjutsu-light/motion-transfer/v1.0`: up to 15 s, keeps the source audio, cheaper (720p ≈ $0.15/s).
- `higgsfield/genjutsu/object-swap/v1.0`: same body, swaps an object; needs at least 409,600 pixels per frame.
- `higgsfield/genjutsu/restyle/v1.0`: adds `preset_id`* from `GET /models/higgsfield/genjutsu/restyle/v1.0/presets`; `image_urls` optional (0–5).

`prompt` is always sent, as `""` when empty.

## Kling motion control

Animates one reference image with the motion of a 3–30 s video. No `duration`: the output follows the video.

```json
{"image_url": "character.png", "video_url": "motion.mp4", "prompt": "", "keep_original_sound": "yes", "character_orientation": "video"}
```
`kling-video/v3/motion-control/std` (below 1080p, ≈ $0.126/s) or `.../pro` (1080p, ≈ $0.168/s). Leave out `prompt` when it is empty.

## Images

| Job | Endpoint | Body |
|---|---|---|
| Fast photo-real still | `higgsfield-ai/soul/v2/standard` | `{"prompt": "…", "aspect_ratio": "9:16", "batch_size": 1}` (1 or 4) ≈ $0.003 |
| Generate or edit an image | `xai/grok-imagine-image-2.0` | `{"prompt": "…", "image_urls": ["photo.png"]}` ≈ $0.04–0.08 |
| Edit one image | `alibaba/qwen-image-3/edit` | `{"prompt": "…", "image_urls": ["photo.png"]}` ≈ $0.04–0.075 |

Image results come back as `images: [{url}]`; `hf.py` saves each one.

## Picking a model

- A shot from a prompt: Seedance 2.5 (sound included) or Kling 4.0 (cheaper per second, sharper 1080p).
- Drafts: Kling 4.0 Flash, or Seedance 2.5 at 480p, then rerun the keeper.
- Animate a still: Seedance 2.5 or Kling 4.0 image to video.
- Put a person into an existing video: Genjutsu Light first, full Genjutsu for longer or harder clips.
- Every other model, with its fields: [`models.md`](models.md).
