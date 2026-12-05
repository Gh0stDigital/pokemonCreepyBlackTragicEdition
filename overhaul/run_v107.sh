#!/bin/bash
# v107 checks (from overhaul/): bash run_v107.sh  -- v106 suite + t108_v107.py (ROCKET route part 2: NUGGET BRIDGE join question, RECRUIT)
export PYTHONIOENCODING=utf-8 CB_ROM=${CB_ROM:-Creepy_Black_Mu_v107.gb}; PY="${PY:-$TEMP/claude/cbvenv/Scripts/python}"
CB_ROM=$CB_ROM PY=$PY bash run_v106.sh
for md in yes no after ctl black; do
  echo "=== t108_v107.py $md"; timeout 2400 $PY -u t108_v107.py $md 2>&1 | grep -v -i sdl | grep -E "PASS|FAIL|SKIP|Error|assert"
done
