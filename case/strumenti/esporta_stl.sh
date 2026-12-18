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
  # macOS: qualsiasi app OpenSCAD*.app (anche le versioni nightly) in /Applications o ~/Applications
  for app in /Applications/OpenSCAD*.app "$HOME"/Applications/OpenSCAD*.app; do
    if [ -x "$app/Contents/MacOS/OpenSCAD" ]; then OPENSCAD="$app/Contents/MacOS/OpenSCAD"; break; fi
  done
fi
if [ -z "$OPENSCAD" ] && command -v mdfind >/dev/null 2>&1; then
  app=$(mdfind "kMDItemContentType == 'com.apple.application-bundle' && kMDItemFSName == 'OpenSCAD*'" | head -n 1)
  [ -n "$app" ] && [ -x "$app/Contents/MacOS/OpenSCAD" ] && OPENSCAD="$app/Contents/MacOS/OpenSCAD"
fi
[ -n "$OPENSCAD" ] || OPENSCAD=openscad
command -v "$OPENSCAD" >/dev/null 2>&1 || [ -x "$OPENSCAD" ] || {
  echo "OpenSCAD non trovato. Indica il percorso, es.:"
  echo "  OPENSCAD=\"/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD\" $0 $SCAD $PARTS"
  exit 1
}
echo "OpenSCAD: $OPENSCAD"

OUT="$(dirname "$SCAD")/stl"
mkdir -p "$OUT"
for p in $PARTS; do
  echo "== $p"
  "$OPENSCAD" -o "$OUT/$p.stl" -D "part=\"$p\"" "$SCAD"
done
echo "Fatto: $OUT"
