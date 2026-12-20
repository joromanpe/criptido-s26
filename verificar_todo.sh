#!/bin/sh
# Re-runs every verifier in verificadores/ with python3 -I and compares its output,
# byte for byte, with the stored output in salidas/. Runs in a temporary folder.
set -u
raiz=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
fallos=0
for py in "$raiz"/verificadores/*.py; do
  n=$(basename "$py" .py)
  cp "$raiz"/verificadores/*.py "$tmp"/
  ( cd "$tmp" && python3 -I "$n.py" > "$n.out" 2> "$n.err" )
  if cmp -s "$tmp/$n.out" "$raiz/salidas/$n.txt" && [ ! -s "$tmp/$n.err" ]; then
    echo "OK     $n"
  else
    echo "FALLO  $n"; fallos=$((fallos + 1))
  fi
done
rm -rf "$tmp"
echo "fallos: $fallos"
[ "$fallos" -eq 0 ]
