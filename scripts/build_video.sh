#!/usr/bin/env bash
# RETIRED (17 Dec 2026): the v1 look with yellow caption boxes. Use scripts/render_short.py (Archive Pop v2).
# Build a 1080x1920 CreaVisions short in the "Archive Pop" brand style.
#
# Usage:
#   scripts/build_video.sh -n narration.(mp3|wav) -s captions.srt -o out.mp4 \
#       [-p "US PATENT 556,248 · 1896"] [-t "A HAT THAT SAYS HELLO"] [-q "WOULD YOU WEAR ONE?"] \
#       [-m music.mp3] [-d "5.3,2.6,..."] img1.png img2.png ...
#
#   -p  source stamp (red, top)          -t  hook title card for the first 2.5 s
#   -q  end-card line under the wordmark  -d  per-image durations (from align_captions.py phrase starts)
#
# Each image gets a slow push-in on archive paper. Captions use the brand highlighter style.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
FONTS="$HERE/../brand/fonts"
ANTON="$FONTS/Anton-Regular.ttf"
BITTER="$FONTS/Bitter-Bold.ttf"   # static bold cut of Bitter-Variable (drawtext cannot pick a weight)
PAPER=0xF3EDE0; INK=0x161616; RED=0xE63B2E; HL=0xFFD23F

MUSIC="" ; NARR="" ; SRT="" ; PATENT="" ; OUT="out.mp4" ; DURS="" ; HOOK="" ; ENDQ=""
while getopts "n:s:p:o:m:d:t:q:" opt; do
  case $opt in
    n) NARR=$OPTARG ;; s) SRT=$OPTARG ;; p) PATENT=$OPTARG ;; o) OUT=$OPTARG ;; m) MUSIC=$OPTARG ;;
    d) DURS=$OPTARG ;; t) HOOK=$OPTARG ;; q) ENDQ=$OPTARG ;;
    *) echo "bad option" >&2; exit 1 ;;
  esac
done
shift $((OPTIND - 1))
[ $# -ge 1 ] && [ -n "$NARR" ] && [ -n "$SRT" ] || { echo "need -n, -s and at least one image" >&2; exit 1; }

W=1080; H=1920; FPS=30
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NARR")
DUR=$(python3 -c "print(round($DUR + 1.2, 2))")              # tail for the end card
N=$#
read -r -a PERS <<< "$(python3 -c "
d=[float(x) for x in '$DURS'.split(',') if x.strip()][:$N-1] if '$DURS' else []
d=d+[$DUR/$N]*($N-1-len(d)); d.append(max($DUR-sum(d),0.5)); print(' '.join(f'{x:.3f}' for x in d))")"

# 1. One clip per image: as large as fits (max 1000x1500) on archive paper, slow push-in.
i=0
for img in "$@"; do
  PER=${PERS[$i]}
  FRAMES=$(python3 -c "import math; print(math.ceil($PER * $FPS))")
  i=$((i + 1))
  ffmpeg -y -v error -loop 1 -i "$img" -t "$PER" -filter_complex "
    color=c=$PAPER:s=$((W*2))x$((H*2)):r=$FPS[bg];
    [0:v]scale=2000:3000:force_original_aspect_ratio=decrease,format=rgba[fg];
    [bg][fg]overlay=(W-w)/2:(H-h)/2,
    zoompan=z='min(1+0.0010*on,1.20)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$FRAMES:s=${W}x${H}:fps=$FPS,
    format=yuv420p" -frames:v "$FRAMES" -c:v libx264 -preset veryfast -crf 19 "$TMP/clip$i.mp4"
  echo "file '$TMP/clip$i.mp4'" >> "$TMP/list.txt"
done
ffmpeg -y -v error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$TMP/visual.mp4"

# 2. Brand overlays.
cp "$SRT" "$TMP/subs.srt"
# Highlighter captions: Anton, ink on a yellow box (ASS colours are &HAABBGGRR).
STYLE="FontName=Anton,FontSize=17,PrimaryColour=&H00161616,BackColour=&H003FD2FF,OutlineColour=&H003FD2FF,BorderStyle=3,Outline=6,Shadow=0,Alignment=2,MarginV=78,Spacing=0.5"
VF="subtitles=$TMP/subs.srt:fontsdir=$FONTS:force_style='$STYLE'"
END_T=$(python3 -c "print(max($DUR-1.8,0))")

esc() { printf '%s' "$1" | sed -e "s/\\\\/\\\\\\\\/g" -e "s/'/\\\\'/g" -e 's/:/\\:/g' -e 's/%/\\%/g'; }

if [ -n "$PATENT" ]; then
  VF="$VF,drawtext=fontfile=$BITTER:text='$(esc "$PATENT")':fontcolor=white:fontsize=44:x=(w-text_w)/2:y=170:box=1:boxcolor=$RED:boxborderw=20:enable='lt(t,$END_T)'"
fi
if [ -n "$HOOK" ]; then
  python3 - "$HOOK" > "$TMP/hook.txt" <<'EOF'
import sys, textwrap
print("\n".join(textwrap.wrap(sys.argv[1].upper(), 14)), end="")
EOF
  VF="$VF,drawtext=fontfile=$ANTON:textfile=$TMP/hook.txt:fontcolor=$INK:fontsize=118:line_spacing=10:x=(w-text_w)/2:y=330:box=1:boxcolor=$HL:boxborderw=28:enable='lt(t,2.5)'"
fi
# End card: wordmark (+ optional line) on paper.
VF="$VF,drawbox=x=0:y=150:w=$W:h=300:color=$PAPER@1:t=fill:enable='gte(t,$END_T)'"
VF="$VF,drawtext=fontfile=$ANTON:text='CREAVISIONS':fontcolor=$INK:fontsize=120:x=(w-text_w)/2:y=190:enable='gte(t,$END_T)'"
VF="$VF,drawbox=x=(iw-520)/2:y=335:w=520:h=10:color=$RED@1:t=fill:enable='gte(t,$END_T)'"
if [ -n "$ENDQ" ]; then
  VF="$VF,drawtext=fontfile=$ANTON:text='$(esc "$ENDQ")':fontcolor=$RED:fontsize=54:x=(w-text_w)/2:y=360:enable='gte(t,$END_T)'"
fi

# 3. Audio: narration on top, optional music low underneath.
if [ -n "$MUSIC" ]; then
  AF="[1:a]volume=1.0[v];[2:a]volume=0.12,afade=t=out:st=$(python3 -c "print(max($DUR-1.5,0))"):d=1.5[m];[v][m]amix=inputs=2:duration=longest:dropout_transition=0[a]"
  ffmpeg -y -v error -i "$TMP/visual.mp4" -i "$NARR" -stream_loop -1 -i "$MUSIC" \
    -filter_complex "[0:v]$VF[vo];$AF" -map "[vo]" -map "[a]" -t "$DUR" \
    -c:v libx264 -preset veryfast -crf 19 -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -y -v error -i "$TMP/visual.mp4" -i "$NARR" -filter_complex "[0:v]$VF[vo];[1:a]apad[a]" -map "[vo]" -map "[a]" -t "$DUR" \
    -c:v libx264 -preset veryfast -crf 19 -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
echo "built $OUT (${DUR}s)"
