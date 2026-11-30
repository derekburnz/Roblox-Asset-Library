#!/bin/bash
# final.sh slug... : cues + final frames (Cycles 6 spp, 50%) for each slug in turn
cd /tmp/claude-0/rs
export CATCAFE_BLENDER=/tmp/claude-0/main/assets/cat-cafe/blender STORY_CYCLES=1 STORY_SAMPLES=6 STORY_PCT=50
for s in "$@"; do
  rm -rf videos/$s/frames videos/$s/blend
  /tmp/claude-0/venv/bin/python tools/render.py -- $s cues 2>&1 | grep -E "cues:|FAILED"
  /tmp/claude-0/venv/bin/python tools/render.py -- $s final 2>&1 | grep -E "ok [0-9]|FAILED|Error"
  echo "$s frames: $(ls videos/$s/frames | wc -l) at $(date -u +%T)"
done
echo ALLDONE
