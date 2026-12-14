#!/bin/bash
set -euo pipefail
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
dpkg-query -W libgmp-dev libmpfr-dev
for cc in gcc clang-18; do
 "$cc" --version
 for isa in x86-64 x86-64-v3; do
  name=$cc-$isa
  echo "build $name"
  timeout 120 "$cc" -O2 -frounding-math -fno-fast-math -ffp-contract=off -fno-builtin -march="$isa" -DCORE_MATH_SUPPORT_ERRNO probe.c pow.c -lmpfr -lgmp -lm -o "$name"
  nm "$name" | grep ' T cr_pow$'
  for mutant in b r; do
    rc=0
    timeout 60 "./$name" "$mutant" < cert.txt > "$name-$mutant.csv" || rc=$?
    test "$rc" = 1
    test "$(wc -l < "$name-$mutant.csv")" = 2577
  done
  echo "replay $name"
  rc=0
  timeout 300 "./$name" < all.txt > "$name.csv" || rc=$?
  test "$rc" -le 1
  test "$(wc -l < "$name.csv")" = 25481
 done
done
