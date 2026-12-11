#!/usr/bin/env bash
# Build a 1080x1920 short from patent drawing images, narration, captions and optional music.
#
# Usage:
#   scripts/build_video.sh -n narration.mp3 -s captions.srt -p "US 556,248" -o out.mp4 [-m music.mp3] [-d "5.3,2.6,..."] img1.png img2.png ...
#
# Each image gets a slow push-in (Ken Burns). With -d, image i is shown for the i-th
# duration (seconds; the last image runs to the end); without it, images share the length equally.
# Use the phrase starts from scripts/align_captions.py to cut on the narration.
# Captions are burned in inside the safe zone; the patent number stays on screen.
set -euo pipefail

MUSIC="" ; NARR="" ; SRT="" ; PATENT="" ; OUT="out.mp4" ; DURS=""
while getopts "n:s:p:o:m:d:" opt; do
  case $opt in
    n) NARR=$OPTARG ;; s) SRT=$OPTARG ;; p) PATENT=$OPTARG ;; o) OUT=$OPTARG ;; m) MUSIC=$OPTARG ;; d) DURS=$OPTARG ;;
    *) echo "bad option" >&2; exit 1 ;;
  esac
done
shift $((OPTIND - 1))
[ $# -ge 1 ] && [ -n "$NARR" ] && [ -n "$SRT" ] || { echo "need -n, -s and at least one image" >&2; exit 1; }

W=1080; H=1920; FPS=30
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NARR")
DUR=$(python3 -c "print(round($DUR + 0.6, 2))")              # small tail after the last word
N=$#
# Per-image durations: from -d, else equal shares; the last image absorbs the remainder.
read -r -a PERS <<< "$(python3 -c "
d=[float(x) for x in '$DURS'.split(',') if x.strip()][:$N-1] if '$DURS' else []
d=d+[$DUR/$N]*($N-1-len(d)); d.append(max($DUR-sum(d),0.5)); print(' '.join(f'{x:.3f}' for x in d))")"

# 1. One clip per image: fit on a paper-white canvas, then slow zoom toward the centre.
i=0
for img in "$@"; do
  PER=${PERS[$i]}
  FRAMES=$(python3 -c "import math; print(math.ceil($PER * $FPS))")
  i=$((i + 1))
  ffmpeg -y -v error -loop 1 -i "$img" -t "$PER" -filter_complex "
    color=c=0xF4F1EA:s=${W}x${H}:r=$FPS[bg];
    [0:v]scale=${W}*2:-1,format=rgba[fg0];
    [fg0]scale='min(iw,${W}*2)':'min(ih,${H}*2)':force_original_aspect_ratio=decrease[fg];
    [bg]scale=${W}*2:${H}*2[bg2];
    [bg2][fg]overlay=(W-w)/2:(H-h)/2,
    zoompan=z='min(1+0.0009*on,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$FRAMES:s=${W}x${H}:fps=$FPS,
    format=yuv420p" -frames:v "$FRAMES" -c:v libx264 -preset veryfast -crf 20 "$TMP/clip$i.mp4"
  echo "file '$TMP/clip$i.mp4'" >> "$TMP/list.txt"
done
ffmpeg -y -v error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$TMP/visual.mp4"

# 2. Captions (safe zone: bottom margin ~22%) and patent number badge (top).
cp "$SRT" "$TMP/subs.srt"
STYLE="FontName=DejaVu Sans,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=110"
VF="subtitles=$TMP/subs.srt:force_style='$STYLE'"
if [ -n "$PATENT" ]; then
  SAFE_PATENT=$(printf '%s' "$PATENT" | sed "s/[:']/\\\\&/g")
  VF="$VF,drawtext=text='$SAFE_PATENT':fontcolor=0x1A1A1A:fontsize=44:x=(w-text_w)/2:y=150:box=1:boxcolor=0xF4F1EA@0.85:boxborderw=18"
fi

# 3. Audio: narration on top, music ducked low underneath.
if [ -n "$MUSIC" ]; then
  AF="[1:a]volume=1.0[v];[2:a]volume=0.12,afade=t=out:st=$(python3 -c "print(max($DUR-1.5,0))"):d=1.5[m];[v][m]amix=inputs=2:duration=first:dropout_transition=0[a]"
  ffmpeg -y -v error -i "$TMP/visual.mp4" -i "$NARR" -stream_loop -1 -i "$MUSIC" \
    -filter_complex "[0:v]$VF[vo];$AF" -map "[vo]" -map "[a]" -t "$DUR" \
    -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -y -v error -i "$TMP/visual.mp4" -i "$NARR" -vf "$VF" -map 0:v -map 1:a -t "$DUR" \
    -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
echo "built $OUT (${DUR}s)"
