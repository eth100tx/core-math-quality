#!/bin/bash
set -euo pipefail
src=$(realpath "$1")/src/binary64
out=$(realpath "$2")
here=$(dirname "$(realpath "$0")")
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
export OMP_NUM_THREADS=1
opts=(-O3 -march=x86-64-v3 -fno-fast-math -fno-math-errno -frounding-math -ffp-contract=off -DCORE_MATH_CHECK_INEXACT)
for cc in gcc clang-18; do
  extra=()
  if test "$cc" = gcc; then extra=(-fsignaling-nans); fi
  echo "$cc witness"
  timeout 30 "$cc" "${opts[@]}" "${extra[@]}" "$src/hypot/hypot.c" "$here/../2026-12-16-fenv/witness.c" -lm -o "$out/witness"
  timeout 10 "$out/witness"
done
timeout 30 gcc "${opts[@]}" -fsignaling-nans -I"$src/hypot" -I"$src/support" "$src/support/check_worst.c" "$src/hypot/hypot_mpfr.c" "$src/hypot/hypot.c" -lm -lmpfr -lgmp -o "$out/worst"
for m in rndn rndu rndd rndz; do
  echo "gcc $m"
  timeout 60 "$out/worst" --"$m" < "$src/hypot/hypot.wc"
done
