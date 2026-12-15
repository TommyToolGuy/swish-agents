#!/usr/bin/env bash
# Extract timestamped frames and contact sheets from a basketball clip.
# Usage: extract_frames.sh <video> <out_dir> [fps=4] [start_sec] [end_sec]
#   Scan a whole clip at 4 fps, then re-run on the key window at 12-24 fps.
set -euo pipefail
VID="$1"; OUT="$2"; FPS="${3:-4}"; SS="${4:-}"; TO="${5:-}"
command -v ffmpeg >/dev/null || { echo "ffmpeg not found" >&2; exit 1; }
mkdir -p "$OUT"
RANGE=()
[ -n "$SS" ] && RANGE+=(-ss "$SS")
[ -n "$TO" ] && RANGE+=(-to "$TO")
FONT=$(fc-match -f '%{file}' sans 2>/dev/null || true)
OFF="${SS:-0}"
# Burned-in timestamps show SOURCE time (offset by start_sec), so they can be cited in move records.
DT="drawtext=text='%{pts\:hms\:$OFF}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6"
[ -n "$FONT" ] && DT="drawtext=fontfile=$FONT:text='%{pts\:hms\:$OFF}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6"
ffmpeg -v error -y "${RANGE[@]}" -i "$VID" -vf "fps=$FPS,scale=360:-1,$DT" "$OUT/f_%04d.jpg"
N=$(ls "$OUT"/f_*.jpg | wc -l)
ffmpeg -v error -y -pattern_type glob -i "$OUT/f_*.jpg" -vf "tile=8x4" "$OUT/sheet_%02d.jpg"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$VID" > "$OUT/probe.txt" || true
echo "frames: $N  sheets: $(ls "$OUT"/sheet_*.jpg | wc -l)  dir: $OUT"
