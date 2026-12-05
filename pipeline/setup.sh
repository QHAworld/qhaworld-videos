#!/usr/bin/env bash
# One-time setup in a fresh session: python deps, Urdu fonts, Urdu voices. Run from anywhere.
set -e
D="$(cd "$(dirname "$0")" && pwd)/assets"; mkdir -p "$D"
pip install --break-system-packages -q piper-tts pillow numpy 2>&1 | grep -v -i warning || true
G=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -s "$D/nastaliq.ttf" ] || curl -sSL -o "$D/nastaliq.ttf" "$G/notonastaliqurdu/NotoNastaliqUrdu%5Bwght%5D.ttf"
[ -s "$D/naskh.ttf" ] || curl -sSL -o "$D/naskh.ttf" "$G/notonaskharabic/NotoNaskhArabic%5Bwght%5D.ttf"
H=https://huggingface.co
get(){ [ -s "$D/$2" ] || curl -sSL -m 600 -o "$D/$2" "$H/$1"; }
get IhorShevchuk/piper-voice-ur-fasih/resolve/main/ur_PK-fasih-medium-model.onnx fasih.onnx
get IhorShevchuk/piper-voice-ur-fasih/resolve/main/ur_PK-fasih-medium-model.onnx.json fasih.onnx.json
get mahwizzzz/piper-voice-ur-aegis-female/resolve/main/ur_PK-aegis_female-medium.onnx aegis.onnx
get mahwizzzz/piper-voice-ur-aegis-female/resolve/main/ur_PK-aegis_female-medium.onnx.json aegis.onnx.json
get ArmanMunir/fetchly-urdu-tts-piper/resolve/main/urdu_female.onnx urdu_female.onnx
get ArmanMunir/fetchly-urdu-tts-piper/resolve/main/urdu_female.onnx.json urdu_female.onnx.json
python3 -c "from PIL import features; assert features.check('raqm'), 'Pillow needs raqm for Urdu text'"
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || echo "WARNING: ffmpeg has no rubberband filter (pitch-shifted voices will fail)"
ls -la "$D"
