#!/bin/sh
# Esporta in STL tutte le parti di una scatola, una per file, con OpenSCAD da riga di comando.
#
# Uso:   ./esporta_stl.sh ../v3/esp32c6-lab-carrier-case-v3.scad base lid cover leg oled_test
# Senza parti elencate esporta quelle della v3: base lid cover leg.
# Gli STL finiscono in una cartella "stl" accanto al file .scad (es. case/v3/stl/base.stl).
#
# OpenSCAD: su macOS viene cercato nell'app, altrimenti nel PATH; si puo' forzare con
#   OPENSCAD=/percorso/openscad ./esporta_stl.sh ...
set -e

SCAD="$1"
[ -n "$SCAD" ] && [ -f "$SCAD" ] || { echo "uso: $0 file.scad [parte ...]"; exit 1; }
shift
PARTS="${*:-base lid cover leg}"

if [ -z "$OPENSCAD" ]; then
  if [ -x /Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD ]; then
    OPENSCAD=/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD
  else
    OPENSCAD=openscad
  fi
fi

OUT="$(dirname "$SCAD")/stl"
mkdir -p "$OUT"
for p in $PARTS; do
  echo "== $p"
  "$OPENSCAD" -o "$OUT/$p.stl" -D "part=\"$p\"" "$SCAD"
done
echo "Fatto: $OUT"
