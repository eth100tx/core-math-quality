#!/bin/bash
# Arguments are the root of a clean upstream snapshot and a fresh work directory.
set -euo pipefail
src=$(realpath "$1")
mkdir "$2"
w=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
cd "$w"
for f in exp sin log; do
  mkdir -p "src/binary16/$f"
  cp "$src/src/binary16/$f/${f}f16.c" "src/binary16/$f/"
done
sha256sum -c "$here/sources.sha256"
git apply --check "$here/nonfinite.patch"
git apply "$here/nonfinite.patch"
for cc in gcc clang-18; do
 "$cc" --version
 for arch in x86-64 x86-64-v3; do
  for er in off on; do
   name="$cc-$arch-$er"
   flags=(-O2 -frounding-math -fno-fast-math -ffp-contract=off -fno-builtin -march="$arch")
   if test "$er" = on; then flags+=(-DCORE_MATH_SUPPORT_ERRNO); fi
   echo "$name"
   for f in exp sin log; do
    p="src/binary16/$f/${f}f16.c"
    timeout 45 "$cc" "${flags[@]}" -c "$src/$p" -o "$f.o"
    timeout 45 "$cc" "${flags[@]}" "-Dcr_${f}f16=new_${f}f16" "-D${f}f16=dummy_${f}f16" -c "$p" -o "new_$f.o"
   done
   timeout 45 "$cc" "${flags[@]}" "$here/check.c" ./*.o -lm -o "$name"
   rc=0
   timeout 90 "./$name" > "$name.txt" || rc=$?
   test "$rc" -le 1
   test "$(wc -l < "$name.txt")" = 13
   if test "$rc" = 1; then echo "mismatch in $name"; failed=1; fi
  done
 done
done
exit "${failed:-0}"
