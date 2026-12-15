# Motion design JS — outils installés (12 déc. 2026)
Projet principal: ce dossier. Preuves: ../proofs-js/
## Remotion (720×1280, 3s)
npx remotion render src/index.jsx GlassTitle ../proofs-js/remotion-glass-720x1280.mp4 --codec=h264 --crf=20 --concurrency=2
Studio: npx remotion studio src/index.jsx
## sharp / versions
node test-sharp.js ; node test-versions.js
## HyperFrames (HTML+GSAP -> MP4, réutilise le Chrome Remotion, TMPDIR hors /tmp)
cd hyperframes-test
export TMPDIR=$PWD/../.tmp DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_CACHE_DIR=$PWD/../.hyperframes-cache PRODUCER_HEADLESS_SHELL_PATH=$PWD/../node_modules/.remotion/chrome-headless-shell/158.0.8127.2-remotion-v3/linux64/chrome-headless-shell-linux64/chrome-headless-shell
mkdir -p ../.tmp ../.hf-extract
npx --prefix .. hyperframes check
npx --prefix .. hyperframes render --output ../../proofs-js/hyperframes-720x1280.mp4 --frames-cache-dir $PWD/../.hf-extract
## Motion Canvas (compile OK; rendu vidéo via éditeur navigateur)
cd motion-canvas && npx vite build   # ou: npx vite (éditeur)
## GSAP/three/p5/lottie-web
Bibliothèques navigateur dans node_modules (gsap, three, p5/lib/p5.min.js, lottie-web/build/player/lottie.min.js) — à inclure dans compositions Remotion/HyperFrames/HTML.
