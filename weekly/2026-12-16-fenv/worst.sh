#!/bin/bash
set -eu
src=$(realpath "$1")/src/binary64
work=$(realpath "$2")
wc=$(realpath "$3")
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
export OMP_NUM_THREADS=1
echo "0ccf8be8b70eac41c87749928a1e2d8bf74b714812a4cb2dcdcd3e4f11b5dfec  $wc" | sha256sum -c --status
for f in hypot-base hypot-trial; do
 timeout 30 gcc -O3 -march=x86-64-v3 -fno-fast-math -fno-math-errno -frounding-math -fsignaling-nans -ffp-contract=off -DCORE_MATH_CHECK_INEXACT -I"$src/hypot" -I"$src/support" "$src/support/check_worst.c" "$src/hypot/hypot_mpfr.c" "$work/$f.c" -lm -lmpfr -lgmp -o "$work/$f-worst"
 for m in rndn rndu rndd rndz; do
  echo "$f $m"
  rc=0; timeout 60 "$work/$f-worst" --"$m" < "$wc" || rc=$?
  echo "exit $rc"
  if test "$f" = hypot-trial; then test "$rc" = 0; else test "$rc" = 1; fi
 done
done
