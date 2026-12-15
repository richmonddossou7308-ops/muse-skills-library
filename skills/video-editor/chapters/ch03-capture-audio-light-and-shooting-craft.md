# Chapter 3: Capture, Audio, Light and Shooting Craft

## Purpose
Editing is limited by what was captured. This chapter covers the order of investment in equipment, the capture habits that make the edit fast, in-camera transitions and moves, stabilisation, and syncing. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Camera and codec specifics belong to `filmcraft-expert`; conversion commands to `ffmpeg`.

## 3.1 Invest in audio first, then light, then image
- **Principle**: A microphone improves comprehension more than an expensive camera: viewers who cannot follow the words leave, and retention is a signal platforms cite. (platform-statement for the retention link; practitioner for the ranking)
- **How it works**: Modest picture is tolerated; poor audio is not. Soft front light fixes more than extra resolution. A modern phone is enough for the image.
- **Moves**: Buy in order: the phone you already have, then a microphone, then soft natural or LED light, then tripod and headphones; postpone gimbals, booms, separate recorders and capture cards. Film near a window or in natural light and check the light in the actual space before the shoot, since glass walls and dark corners need different fixes. Check audio on headphones or in a noisy room before posting.
- **Evidence**: platform-statement and practitioner.
- Sources disagree: most practitioners put the microphone first; one dissenting view says the camera matters more on some platforms unless the phone is already enough. Models and prices age quickly; the order is the durable part.
- **Trade-off**: Free editing software is enough at the start; the real cost is time, not licences.
- **Does not hold when**: the deliverable is cinematic footage for a large screen, where the camera and lenses weigh more.

## 3.2 Buy to solve a named problem
- **Principle**: Buy only to solve the real limit of the content, not to upgrade in general. Choose tools after the format, not before. (general)
- **Moves**: Name the problem (echoing audio, face in shadow, unstable image) and buy what fixes it; changing the camera when the problem is the room fixes nothing. Group tools into capture (phone, light, microphone, tripod), editing, and organisation (calendar, scheduling, tracking); record which tool solves which problem. A built-in video tool in a design app suits simple branded clips; multicamera work, colour grading, complex audio mix and technical delivery need a dedicated editor, so list what the clip needs before choosing.
- **Evidence**: general; practitioner for the tool split.
- **Trade-off**: Waiting for a concrete limit delays upgrades that would have saved time.
- **Does not hold when**: the same gear will be rented or reused across many jobs, where a general upgrade amortises.
- **Risk**: Gear bought before diagnosing the problem wastes money. Safe alternative: check the room and the light first.

## 3.3 Reduce friction at capture
- **Principle**: A set-up that is always ready makes recording quick, and batching tasks speeds production. (practitioner; one author's method)
- **Moves**: Keep lights, microphone and camera ready in one recording spot. Mark cut points during recording so editing after an error is fast. Record two takes of the hook and extra cutaway shots. Film one format at a time: talking-head first, then demonstrations, then voice-over.
- **Evidence**: practitioner.
- **Trade-off**: A fixed spot can make every video look the same; vary locations deliberately.
- **Does not hold when**: the shoot is on location and cannot be reset.

## 3.4 A spoken piece to camera
- **Principle**: A spoken story builds closeness quickly, and it must still work with the sound off. (general)
- **Moves**: Look at the lens, not the screen. One idea per frame and short sentences; front lighting; speak from three keywords rather than a script. Test the frame with the sound off.
- **Evidence**: general.
- **Trade-off**: Unscripted delivery can ramble; the keywords are the guard.
- **Does not hold when**: legal or technical content requires exact wording.
- **Risk**: A spoken clip with no captions is lost for viewers who watch muted. Safe alternative: always add captions and test the first frame silent.

## 3.5 Steady footage and the cost of stabilisation
- **Principle**: Steady footage and good light reduce shake and make stabilisation work better. Software stabilisation removes frame movement at the cost of image area: the frame is cropped, and the stronger the correction, the more is lost. (practitioner; general)
- **Moves**: Rest the elbows against the body, use a monopod, tripod or selfie stick, and film in bright places. Compose with margin around the subject so cropping does not remove important content. In post, stabilise before grading so windows and trackers work on a steadier image; keep the crop as small as possible and zoom only to hide borders. Pick the mode by the motion: perspective-based correction handles pan, tilt, zoom and rotation while keeping perspective; similarity-based does the same without perspective; translation-only handles lateral shake. Start with the default, switch to similarity if perspective distorts the image, and judge by scrubbing.
- **Evidence**: practitioner. Details of each mode, such as zoom behaviour, were not consistent across sources; verify on the clip. Built-in stabilisation does not let you choose which parts of the frame guide the analysis; a dedicated tracking tool may be needed.
- **Trade-off**: Cropping reduces resolution and can fight a vertical safe area.
- **Does not hold when**: the shot is locked off on a tripod; stabilising it only crops it.

## 3.6 In-camera transitions: the reveal and the motion-blur cut
- **Principle**: Some transitions are made at the shoot. A reveal hides a result behind a gesture and cuts when the gesture covers the lens; a motion cut joins two clips at the point of maximum motion blur. (practitioner)
- **Moves**: For a reveal, film until the hand covers the lens, stop, start again with the hand still over the lens and reveal the new scene; cut the first clip at the covering and the second when the hand moves. Keep position, distance and light the same between takes. For a motion cut, keep the speed and direction of the passing object the same in both clips; mark the camera position on the floor so the movement can be repeated.
- **Evidence**: practitioner; not independently verified.
- **Trade-off**: Needs repeatable framing and consistent light; differences in lighting make the cut visible.
- **Does not hold when**: the set or light cannot be held constant between takes.

## 3.7 Hyperlapse and time-lapse
- **Principle**: A hyperlapse depends on repeatable, steady movement: a route chosen before filming, steady support, abundant light and a constant walking pace. (practitioner)
- **Moves**: Choose route and subject first; support the camera with the elbows against the body or a stand; keep pace constant. Pair a condensed clip with text that explains what is seen, and cut a time-lapse of ten to fifteen seconds in which nothing visibly changes.
- **Evidence**: practitioner and a rule of thumb that no source measured; speed values and advanced transition methods were not verified.
- **Trade-off**: Shooting for it is slow; the gain is a visible change in seconds.
- **Does not hold when**: the process has no visible state change.

## 3.8 Sync separate audio and multiple cameras
- **Principle**: For multi-camera or separately recorded audio, sync by waveform is generally more reliable than sync by timecode, because timecode can drift over a shooting day. (practitioner)
- **Moves**: Put the video and audio of one take in the same bin and use automatic waveform sync; use timecode only when the cameras share a reliable clock. Check the result by playing and looking at the slate. Clap or use a slate at the start of each take. If a clip does not sync, retry with only that video and audio pair.
- **Evidence**: practitioner. Waveform sync takes longer; one guide states that timecode can drift by a few frames over a day.
- **Trade-off**: Waveform sync needs a usable scratch track on each camera.
- **Does not hold when**: cameras are genlocked or share jam-synced timecode.
