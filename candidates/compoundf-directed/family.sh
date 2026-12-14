#!/bin/bash
set -euo pipefail
src=$(realpath "$1")
mkdir "$2"
w=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
cd "$src"
sha256sum -c "$here/compound.sha256"
for cc in gcc clang-18; do
 echo "$cc"
 timeout 60 "$cc" -O2 -frounding-math -fno-fast-math -ffp-contract=off -fno-builtin -march=x86-64 "$here/family.c" src/binary32/compound/compoundf.c -lmpfr -lgmp -lm -o "$w/$cc"
 timeout 90 "$w/$cc" > "$w/$cc.csv" 2> "$w/$cc.err"
 test "$(wc -l < "$w/$cc.csv")" = 457
done
cmp "$w/gcc.csv" "$w/clang-18.csv"
