#!/bin/bash
set -euo pipefail
work=$(realpath "$1")
cd "$(dirname "$0")"
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
cc=$2
arch=$3
er=$4
b=$work/$cc-$arch-$er
mkdir "$b"
"$cc" --version | head -1
flags=(-O3 -march="$arch" -frounding-math -fno-fast-math -ffp-contract=off -DCORE_MATH_CHECK_INEXACT)
if test "$cc" = gcc; then flags+=(-fsignaling-nans); fi
if test "$er" = on; then flags+=(-DCORE_MATH_SUPPORT_ERRNO); fi
if test "$arch" = x86-64-v3; then flags+=(-DBENCH); fi
obj=()
for name in hypot powf powf16; do
 for v in base trial; do
  f="$name-$v"
  timeout 30 "$cc" "${flags[@]}" -Dcr_$name=${name}_$v -Dpowf16=dummy_$v -c "$work/$f.c" -o "$b/$f.o"
  obj+=("$b/$f.o")
 done
done
timeout 30 "$cc" "${flags[@]}" -Dcr_hypot=prior -c "$work/before.c" -o "$b/prior.o"
timeout 30 "$cc" "${flags[@]}" check.c "${obj[@]}" "$b/prior.o" -lm -o "$b/check"
timeout 100 taskset -c "${CPU:-2}" "$b/check" > "$b/results"
grep -E '^diff|^first|^triples 0 0' "$b/results"
