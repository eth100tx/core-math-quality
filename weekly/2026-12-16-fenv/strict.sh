#!/bin/bash
set -eu
work=$(realpath "$1")
cd "$(dirname "$0")"
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
for cc in gcc clang-18; do
  for v in before hypot-base hypot-trial; do
    echo "$cc $v"
    opts=(-O3 -fno-math-errno -frounding-math -fno-fast-math -ffp-contract=off -march=x86-64-v3 -DCORE_MATH_CHECK_INEXACT)
    if test "$cc" = gcc; then opts+=(-fsignaling-nans); fi
    timeout 30 "$cc" "${opts[@]}" "$work/$v.c" witness.c -lm -o "$work/witness"
    timeout 10 "$work/witness"
  done
done
