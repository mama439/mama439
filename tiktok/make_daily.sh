#!/usr/bin/env bash
# Daily TikTok pair: one story video + one mindset video, each with a ready-to-paste description.
# Usage: ./make_daily.sh <date YYYY-MM-DD> <stories/xxx.py> "<mindset phrase>" <sans|spaced> <seed>
set -euo pipefail
cd "$(dirname "$0")"
DATE=$1; STORY=$2; PHRASE=$3; STYLE=${4:-sans}; SEED=${5:-1}
NAME=$(basename "$STORY" .py); OUT=daily/$DATE; mkdir -p "$OUT"
export HF_HUB_DISABLE_XET=1
# 1) narration (fluid storyteller voice, best of 3 takes per passage)
ENGINE=kyutai KY_VOICE=${KY_VOICE:-unmute-prod-website/fabieng-enhanced-v2.wav} TEMP=0.6 TAKES=2 VOICE_GAP=0.25 SCRIPT_FILE=$STORY VOICE_DIR=cb_$NAME \
  _build/cb_venv/bin/python make_pizza_voice.py | grep -E "^passage|^lines" | cut -c1-160
# 2) story video
NARR_DIR=cb_$NAME TEMPO=1.1 OUT_NAME=$OUT/histoire.mp4 python3 make_story_generic.py "$STORY"
# 3) mindset video: real luxury footage (Mixkit), dark cinematic cuts, phrase split in two halves (A -> B)
#    "<phrase>" may contain "/" to split it: first half shown, then the punchline. Silent: add a TikTok sound.
A=${PHRASE%%/*}; Bp=${PHRASE#*/}; [ "$Bp" = "$PHRASE" ] && Bp=""
SEED=$SEED TEXT_A="$A" TEXT_B="$Bp" python3 make_planb.py "$OUT/mindset.mp4"
ls -la "$OUT"
