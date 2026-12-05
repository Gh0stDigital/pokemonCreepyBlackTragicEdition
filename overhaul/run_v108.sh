#!/bin/bash
# v108 checks (from overhaul/): bash run_v108.sh  -- v107 suite + t109_v108.py (ROCKET route part 3: GAME CORNER guard lets the RECRUIT in)
export PYTHONIOENCODING=utf-8 CB_ROM=${CB_ROM:-Creepy_Black_Mu_v108.gb}; PY="${PY:-$TEMP/claude/cbvenv/Scripts/python}"
CB_ROM=$CB_ROM PY=$PY bash run_v107.sh
for md in recruit ctl black; do
  echo "=== t109_v108.py $md"; timeout 2400 $PY -u t109_v108.py $md 2>&1 | grep -v -i sdl | grep -E "PASS|FAIL|SKIP|Error|assert"
done
