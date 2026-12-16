set -eu
b=$(realpath "$1")/clang-18-x86-64-v3-on
exec 9>"$HOME/.local/state/core-math-quality.lock"
flock -n 9 || exit 73
python3 payload.py "$b/detail.c"
timeout 30 clang-18 -O3 -march=x86-64-v3 -frounding-math -fno-fast-math -ffp-contract=off -DCORE_MATH_CHECK_INEXACT -DCORE_MATH_SUPPORT_ERRNO "$b/detail.c" "$b"/*.o -lm -o "$b/detail"
timeout 60 taskset -c "${CPU:-2}" "$b/detail" > "$b/payload.log"
grep '^first\|^diff' "$b/payload.log"
