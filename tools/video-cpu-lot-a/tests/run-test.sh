#!/bin/sh
# Test réel Wan 2.1 T2V 1.3B CPU — un seul test lourd à la fois
set -e
cd ~/workspace/tools/video-cpu-lot-a
SD=~/workspace/tools/sd-cpp/bin/sd-cli
free -h
if [ ! -f models/wan2.1_t2v_1.3B_q4_K.gguf ]; then
  python3 tests/run-measured.py $SD -M convert \
    --diffusion-model models/wan2.1_t2v_1.3B_fp16.safetensors \
    --type q4_K -o models/wan2.1_t2v_1.3B_q4_K.gguf 2>&1 | tee tests/convert.log
fi
ls -lh models/
free -h
python3 tests/run-measured.py $SD -M vid_gen \
  --diffusion-model models/wan2.1_t2v_1.3B_q4_K.gguf \
  --vae models/wan_2.1_vae.safetensors \
  --t5xxl models/umt5-xxl-encoder-Q4_K_S.gguf \
  -p "a red flamboyant tree in bloom beside a calm lagoon at golden hour, gentle breeze moving the branches, slow camera push-in, photorealistic" \
  -n "blurry, deformed, watermark, text, static, worst quality" \
  --cfg-scale 6.0 --sampling-method euler --flow-shift 8 \
  -W 320 -H 192 --video-frames 17 --fps 8 --steps 12 --seed 42 \
  -t 4 --mmap --vae-tiling --temporal-tiling \
  -o tests/mini-clip-wan21-320x192-17f.mp4 2>&1 | tee tests/generation.log
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames,duration -show_entries format=size,duration tests/mini-clip-wan21-320x192-17f.mp4
