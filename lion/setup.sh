#!/bin/bash
# Prepares a fresh cloud workspace for film.py (about 10 minutes, ~27 GB of free models). Safe to run again.
# Run it as:  nohup ./setup.sh > /tmp/setup.log 2>&1 &     then wait until /tmp/setup.log says SETUP OK
set -u
M=${LION_MODELS:-/home/claude/models}; V=${LION_VENV:-/home/claude/lionvenv}; HF=https://huggingface.co
mkdir -p $M/{rv/{unet,vae,text_encoder,text_encoder_2,tokenizer,tokenizer_2,scheduler},vaefix,ltx/{transformer,vae,sch},t5,chatterbox,asr}
get(){ [ -s "$1" ] && return 0; for i in 1 2 3; do curl -sSL --fail -o "$1.part" "$2" && mv "$1.part" "$1" && return 0; sleep 5; done; echo "FAILED $2"; return 1; }
python3 -c "import torch" 2>/dev/null || pip install --break-system-packages -q torch
command -v fluidsynth >/dev/null && [ -s /usr/share/sounds/sf2/FluidR3_GM.sf2 ] || { apt-get install -y -q fluidsynth fluid-soundfont-gm >/dev/null 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q fluidsynth fluid-soundfont-gm >/dev/null 2>&1; }; }
pip install --break-system-packages -q pretty_midi mido
pip install --break-system-packages -q "diffusers==0.43.0" "transformers==5.26.0" accelerate safetensors sentencepiece protobuf soundfile scipy sherpa-onnx opencv-python-headless playwright
[ -x $V/bin/python ] || { python3 -m venv --system-site-packages $V; $V/bin/pip install -q "transformers==4.57.3" "diffusers==0.35.2" librosa s3tokenizer conformer resemble-perth omegaconf pyloudnorm "setuptools<81"; $V/bin/pip install -q --no-deps "chatterbox-tts==0.1.7"; }
R=$HF/SG161222/RealVisXL_V5.0_Lightning/resolve/main
for f in unet/config.json text_encoder/config.json text_encoder_2/config.json scheduler/scheduler_config.json tokenizer/{merges.txt,vocab.json,special_tokens_map.json,tokenizer_config.json} tokenizer_2/{merges.txt,vocab.json,special_tokens_map.json,tokenizer_config.json} unet/diffusion_pytorch_model.fp16.safetensors text_encoder/model.fp16.safetensors text_encoder_2/model.fp16.safetensors; do get $M/rv/$f $R/$f; done
for f in config.json diffusion_pytorch_model.safetensors; do get $M/vaefix/$f $HF/madebyollin/sdxl-vae-fp16-fix/resolve/main/$f; done
[ "${LION_STYLE:-2}" = 1 ] && { L=$HF/Lightricks/LTX-Video; get $M/ltx/m.safetensors $L/resolve/main/ltxv-2b-0.9.8-distilled.safetensors; }
[ "${LION_STYLE:-2}" = 1 ] && { get $M/ltx/transformer/config.json $L-0.9.5/resolve/main/transformer/config.json; get $M/ltx/vae/config.json $L-0.9.5/resolve/main/vae/config.json; get $M/ltx/sch/scheduler_config.json $L-0.9.5/resolve/main/scheduler/scheduler_config.json; }
[ "${LION_STYLE:-2}" = 1 ] && { get $M/t5/config.json $L/resolve/main/text_encoder/config.json; }
[ "${LION_STYLE:-2}" = 1 ] && { for f in spiece.model special_tokens_map.json tokenizer_config.json added_tokens.json; do get $M/t5/$f $L/resolve/main/tokenizer/$f; done; }
[ "${LION_STYLE:-2}" = 1 ] && { get $M/t5/t5.safetensors $HF/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors; }
for f in ve.pt s3gen.pt t3_mtl23ls_v2.safetensors grapheme_mtl_merged_expanded_v1.json conds.pt Cangjie5_TC.json; do get $M/chatterbox/$f $HF/ResembleAI/chatterbox/resolve/main/$f; done
G=https://github.com; get $M/esr.pth $G/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
if [ ! -s $M/asr/medium-tokens.txt ]; then get /tmp/w.tbz $G/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-medium.tar.bz2 && mkdir -p /tmp/w && tar xjf /tmp/w.tbz -C /tmp/w --wildcards '*int8*' '*tokens*' && mv /tmp/w/*/medium-* $M/asr/; rm -rf /tmp/w /tmp/w.tbz; fi
python3 - <<'P' || playwright install chromium
from playwright.sync_api import sync_playwright
with sync_playwright() as p: p.chromium.launch().close()
P
which ffmpeg montage || echo "FAILED ffmpeg or imagemagick missing"
python3 -c "import torch,diffusers,transformers,cv2,sherpa_onnx,soundfile,scipy" && $V/bin/python -c "import chatterbox.mtl_tts" 2>/dev/null && { [ "${LION_STYLE:-2}" != 1 ] || { [ -s $M/t5/t5.safetensors ] && [ -s $M/ltx/m.safetensors ]; }; } && command -v fluidsynth >/dev/null && python3 -c "import pretty_midi" && [ -s $M/asr/medium-tokens.txt ] && echo "SETUP OK" || echo "SETUP INCOMPLETE"
