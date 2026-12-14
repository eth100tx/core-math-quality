#!/bin/bash
set -euo pipefail
src=$(realpath "$1")
mkdir "$2"
w=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
cd "$src"
sha256sum -c "$here/compound.sha256"
p=src/binary32/compound/compoundf.c
cd "$w"
mkdir -p src/binary32/compound
cp "$src/$p" "$p"
git apply --check "$here/compound.patch"
git apply "$here/compound.patch"
for cc in gcc clang-18; do
 for arch in x86-64 x86-64-v3; do
  for er in off on; do
   flags=(-O2 -frounding-math -fno-fast-math -ffp-contract=off -fno-builtin -march="$arch")
   if test "$er" = on; then flags+=(-DCORE_MATH_SUPPORT_ERRNO); fi
   name="$cc-$arch-$er"
   echo "$name"
   timeout 60 "$cc" "${flags[@]}" "$here/family.c" "$p" -lmpfr -lgmp -lm -o "$name"
   timeout 90 "./$name" > "$name.csv" 2> "$name.err"
   test "$(wc -l < "$name.csv")" = 457
   awk -F, -v er="$er" 'NR>1 {
     k=$1*$2/2
     tiny=(k < -126 || (k == -126 && $3 >= 2))
     if (NF!=9 || $6!=0 || ("x" $4)!=("x" $7) || $5!=$8 ||
         $5!=32+16*tiny || $9!=((er=="on" && tiny)?34:0)) bad++
   } END{print bad+0,"mismatches"; exit (bad>0)}' "$name.csv"
  done
 done
done
