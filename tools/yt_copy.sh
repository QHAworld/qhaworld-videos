#!/bin/sh
# Make a YouTube copy under 4.7 MB (Make free plan file limit is 5 MB).
# usage: tools/yt_copy.sh in.mp4 out-yt.mp4
set -e
IN="$1"; OUT="$2"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
VK=$(python3 -c "print(max(250, int(4.7*8*1000/$D) - 96 - 30))")
T=$(mktemp -d)
ffmpeg -v error -y -i "$IN" -vf scale=720:1280 -c:v libx264 -preset slow -b:v ${VK}k -pass 1 -passlogfile $T/p -an -f mp4 /dev/null
ffmpeg -v error -y -i "$IN" -vf scale=720:1280 -c:v libx264 -preset slow -b:v ${VK}k -maxrate $((VK*2))k -bufsize $((VK*2))k -pass 2 -passlogfile $T/p -c:a aac -b:a 96k -ar 48000 -movflags +faststart "$OUT"
rm -rf $T
S=$(stat -c %s "$OUT"); echo "$OUT $S bytes (video ${VK}k)"
[ "$S" -lt 5000000 ] || { echo "TOO BIG for Make"; exit 1; }
