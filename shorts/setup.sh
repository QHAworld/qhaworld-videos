#!/bin/bash
# Fresh workspace -> voices (Chatterbox), speech check (Whisper), music, Blender. About 10 minutes. Run again if it stops.
# nohup bash shorts/setup.sh > /tmp/setup.log 2>&1 &      wait until the log says SHORTS SETUP OK
D=$(cd "$(dirname "$0")" && pwd); export LION_STYLE=2; BV=${BVENV:-/home/claude/bvenv}; M=${LION_MODELS:-/home/claude/models}; V=${LION_VENV:-/home/claude/lionvenv}
mkdir -p /home/claude/lionsetup && cp -r $D/../lion/. /home/claude/lionsetup/
sed -i 's/^R=\$HF.*$/R=skip/; s/^for f in unet.*$//; s/^for f in config.json diffusion_pytorch.*$//' /home/claude/lionsetup/setup.sh     # the old picture model is not needed
bash /home/claude/lionsetup/setup.sh
command -v uv >/dev/null || pip install --break-system-packages -q uv
[ -x $BV/bin/python ] || uv venv -q --python 3.13 $BV
uv pip install -q --python $BV/bin/python bpy==5.3.1 numpy scipy soundfile opencv-python-headless
$BV/bin/python -c "import bpy, cv2, scipy, soundfile" && [ -s $M/chatterbox/t3_mtl23ls_v2.safetensors ] && [ -s $M/asr/medium-tokens.txt ] && $V/bin/python -c "import chatterbox.mtl_tts" 2>/dev/null && command -v fluidsynth >/dev/null && echo "SHORTS SETUP OK" || echo "SHORTS SETUP INCOMPLETE (run it again)"
