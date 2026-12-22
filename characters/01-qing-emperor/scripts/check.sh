#!/bin/bash
# check.sh OUTDIR sheet.png SCALE SAMPLES views...  (run from the character directory; rebuilds, then renders)
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; O=$1; S=$2; K=$3; N=$4; shift 4
"$B" -b --factory-startup --python scripts/build.py 2>&1 | grep -E "BUILD_OK|rror|line " 
"$B" -b qing_emperor.blend --python scripts/render.py -- $O $K $N "$@" 2>&1 | grep -E "rror:"
../../.venv/Scripts/python.exe scripts/sheet.py $O $S 1000 "$@"
