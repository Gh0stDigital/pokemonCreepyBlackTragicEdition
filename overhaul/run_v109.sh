#!/bin/bash
# v109 checks (from overhaul/): bash run_v109.sh  -- v108 suite + t110_v109.py (ROCKET route part 4: RECRUIT in the hideout)
export PYTHONIOENCODING=utf-8 CB_ROM=${CB_ROM:-Creepy_Black_Mu_v109.gb}; PY="${PY:-$TEMP/claude/cbvenv/Scripts/python}"
CB_ROM=$CB_ROM PY=$PY bash run_v108.sh
for md in flag sight talk; do
  echo "=== t110_v109.py $md"; timeout 2400 $PY -u t110_v109.py $md 2>&1 | grep -v -i sdl | grep -E "PASS|FAIL|SKIP|Error|assert"
done
