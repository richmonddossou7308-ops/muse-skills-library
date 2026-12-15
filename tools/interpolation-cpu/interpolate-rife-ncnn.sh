#!/bin/bash
# Interpolation x2 RIFE v4.6 ncnn en CPU pur (-g -1, aucun Vulkan/GPU).
# Usage: interpolate-rife-ncnn.sh entree.mp4 sortie.mp4 [fps_entree]
# Pipeline: ffmpeg -> frames PNG -> rife-ncnn-vulkan CPU -> ffmpeg fps x2.
# Audio non recopié (le remuxer ensuite si besoin, durée inchangée).
set -euo pipefail
IN="$1"; OUT="$2"
DIR="$(cd "$(dirname "$0")" && pwd)"
FPS="${3:-$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$IN" | awk -F/ '{printf "%.3f", $1/$2}')}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/in" "$TMP/out"
ffmpeg -y -v error -i "$IN" "$TMP/in/%08d.png"
"$DIR/rife-ncnn/rife-ncnn-vulkan" -i "$TMP/in" -o "$TMP/out" \
  -m "$DIR/rife-ncnn/rife-v4.6" -g -1 -j 1:4:1 -f %08d.png
ffmpeg -y -v error -framerate "$(awk "BEGIN{print $FPS*2}")" -i "$TMP/out/%08d.png" \
  -c:v libx264 -crf 16 -pix_fmt yuv420p "$OUT"
echo "OK $OUT fps $FPS -> $(awk "BEGIN{print $FPS*2}")"
