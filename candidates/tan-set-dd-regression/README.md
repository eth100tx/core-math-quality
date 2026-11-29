# Tangent set_dd internal regression

The pinned, already-corrected helper passes **9,637 internal word pairs** in four rounding modes, at GCC 13.3 and Clang 18.1.3 with both O0 and O2. All four configurations produce identical output bytes. This is a reusable regression harness, not a new upstream fix or a public `tan(x)` witness. [Receipt](../../weekly/2026-11-29/set-dd.json)

Two small fixtures isolate the corrected branches:

| c1 | c0 | exact high | exact low |
|---|---|---|---|
| 0 | 1 | 2^-128 | 0 |
| 0 | 0x8000000000000001 | 2^-65 | 2^-128 |

For N = c1*2^64+c0, an exact-integer oracle checks that h is the top 53 bits of N*2^-128, l is nonnegative and smaller than ulp(h), and 0 <= N*2^-128-h-l < 2^-106. For c1=0 the sum must be exact. Fixtures include every 128-bit value with one or two set bits, zero, and additional power/neighbor/tail combinations. These finite checks are not a proof for all word pairs.

Two separately constructed defect controls must fail: removing the shift-by-64 guard is rejected by UBSan; changing the low exponent by one is rejected by exact reconstruction. They are not historical source checkouts, and undefined native output is never used as a reference. Helper calls observed no exception flags and left errno's sentinel unchanged; this says nothing about public tan flags or errno.

On Linux x86-64 with Python 3.10+, GCC and clang-18, obtain `src/binary64/tan/tan.c` from implementation `b464d7d0280f4c5091b8d2fff80b6cb03ab1d37f`. Run under the normal one-runner lock and monitored cap:

```sh
timeout 300 python3 -I -B candidates/tan-set-dd-regression/check.py /path/to/tan.c .work/your-unique-set-dd-run
```

The script refuses a different full-source SHA-256, extracts the unchanged helper and preserves its license. Every build uses `-frounding-math -ffp-contract=off`, baseline x86-64 and UBSan. Do not disable Python assertions. It builds only in the supplied disposable directory. Public-input reachability remains open: a helper tuple cannot be added to tan.wc as if it were an input x. Next, inspect the exact caller mapping before attempting any bounded witness search.
