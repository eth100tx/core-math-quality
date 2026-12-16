#!/bin/bash
set -eu
work=$(realpath "$1")
cd "$(dirname "$0")"
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
for cc in gcc clang-18; do
 for arch in x86-64-v3 x86-64; do
  for e in off on; do
   b=$work/$cc-$arch-$e
   echo "$cc $arch $e"
   mkdir "$b"
   flags=(-O3 -march="$arch" -frounding-math -fno-fast-math -ffp-contract=off -DCORE_MATH_CHECK_INEXACT)
   if test "$cc" = gcc; then flags+=(-fsignaling-nans); fi
   if test "$e" = on; then flags+=(-DCORE_MATH_SUPPORT_ERRNO); fi
   if test "$arch" = x86-64-v3; then flags+=(-DBENCH); fi
   for v in base trial; do
    timeout 30 "$cc" "${flags[@]}" -Dcr_atan2=$v -c "$work/$v.c" -o "$b/$v.o"
   done
   timeout 30 "$cc" "${flags[@]}" angle.c "$b/base.o" "$b/trial.o" -lm -o "$b/check"
   timeout 90 taskset -c "${CPU:-2}" "$b/check" > "$b/results"
   head -1 "$b/results"
  done
 done
done
