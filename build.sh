#!/bin/bash
# Build the modded data.win from YOUR OWN copy of Samurai Gunn.
# Usage: UTMT=/path/to/UndertaleModCli.exe GAME="/path/to/Samurai Gunn" ./build.sh
set -e
: "${UTMT:?set UTMT to UndertaleModCli.exe}"
: "${GAME:?set GAME to the Samurai Gunn install folder}"
cd "$(dirname "$0")"
ORIG="$GAME/_backup_original/data.win"
if [ ! -f "$ORIG" ]; then mkdir -p "$GAME/_backup_original"; cp "$GAME/data.win" "$ORIG"; fi
W() { cygpath -w "$1" 2>/dev/null || echo "$1"; }
mkdir -p work/exp work/build
export SG1_EXP_DIR="$(W "$PWD/work/exp")" SG1_MOD_DIR="$(W "$PWD/work/mod")"

# 1) decompile all code + export the original font frames
[ -d work/dump/CodeEntries ] || "$UTMT" dump "$(W "$ORIG")" -c UMT_DUMP_ALL -o "$(W "$PWD/work/dump")" </dev/null
[ -f work/exp/spr_font_1.png ] || "$UTMT" load "$(W "$ORIG")" -s src/export_font.csx </dev/null

# 2) build the Arabic font atlas and the patched GML
cp src/*.py src/artr.json work/
(cd work && python arfont.py 11 && python patch8.py)

# 3) inject into a copy of data.win
"$UTMT" load "$(W "$ORIG")" -s src/post.csx -s src/import.csx -o "$(W "$PWD/work/build/data.win")" -f </dev/null | tee work/build.log
cp work/build/data.win "$GAME/data.win"
echo "Installed modded data.win into $GAME"
