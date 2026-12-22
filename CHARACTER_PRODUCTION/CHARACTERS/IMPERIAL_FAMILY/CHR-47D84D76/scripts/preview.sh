#!/bin/bash
# preview.sh TMPDIR SCALE% SAMPLES VIEW... : rebuild, render, join into TMPDIR/sheet.png. NOBUILD=1 skips the rebuild.
cd "$(dirname "$0")/.."; BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
K="../../../SHARED_ASSETS/SCRIPTS"; T=$1; Z=$2; N=$3; shift 3
[ -n "$NOBUILD" ] || "$BL" -b --python scripts/build.py 2>&1 | grep -E "BUILD_OK|Error|error|File \"|line " | head -20
rm -f "$T"/*.png; "$BL" -b CHR-47D84D76.blend --python "$K/render_views.py" -- "$T" $Z $N "$@" 2>&1 | grep -E "Error|rror:" | head
../../../../.venv/Scripts/python.exe "$K/sheet.py" "$T/sheet.png" ${H:-768} $(ls -tr "$T"/*.png)
