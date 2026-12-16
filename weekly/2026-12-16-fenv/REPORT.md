# Flag costs and an exact hypot regression · December 16

**Fix binary64 hypot in the optional inexact build first.** For performance, binary64 atan2 had the clearest narrow win. The power guards depend on the workload. These are proposed changes with bounded tests, without a full proof or an adoption claim.

[CORE-MATH base](https://gitlab.inria.fr/core-math/core-math/-/tree/97a2730c0796f8f3a5869f23d922eaf7c748ad41) · [eaa7c0b](https://gitlab.inria.fr/core-math/core-math/-/commit/eaa7c0bf5a4193ff5ae7f0664a45b580290ce110) · [measurements and hashes](evidence.json)

## 1. The snapshot can already contain FE_INEXACT

Compile the implementation and driver with `-DCORE_MATH_CHECK_INEXACT` as described in the upstream README. With flags clear, `cr_hypot(3.,4.)` gives 5 and a spurious FE_INEXACT in all four modes with both compilers. Other flags and errno were zero. The parent a7efb970 and the trial keep it clear. See [witness](witness.c) and [results](strict.log).

At hypot.c:272–287 the normalized operands are 1 and 3/4. Their squared sum is exactly 25/16, but the reciprocal term 8/25 requires rounding. The late snapshot precedes the hard call but follows that division. Restoring it when D is zero at line 188 preserves the unwanted flag. The trial saves before the squares only in the optional build. Default code keeps the late save. Median v3 baseline/trial ratios on comparable magnitudes in the optional build were 0.979–1.013×. No default inexact guarantee or speed claim.

* The [upstream MPFR driver replay](worst.log) on GCC v3 stops in every mode at an **existing** hypot.wc input `0x1.ffffffffffffep+24,0x1p+0`, exact result `0x1.0000000000001p+25`. Trial passed 265,648 checks per mode.
* [Exact controls](check.c) use 256 consecutive-integer parameter pairs (m,n=m−1), legs m²−n² and 2mn, hypotenuse m²+n² checked with 128-bit integers, four exact binary scalings and two sign/order variants. With inexact initially clear, 2,046 of 2,048 calls raised it per mode and build for each seed without FE_INEXACT, versus zero on parent and trial. The two exceptions follow from the source. Both orders of (3,4) scaled by 2^-1074 take the separate two-subnormal path, which already saves early. Preset inexact survived. No wrong values, other flag changes or errno errors in these controls. A separate 786,432 random comparisons per build saw no differences, illustrating why the exact controls matter.

## 2. Remove redundant environment operations in atan2_accurate

At atan2.c:210–212 a successful [feholdexcept](https://man7.org/linux/man-pages/man3/fenv.3.html) has already saved and cleared the flags. Drop the immediate overflow test. At lines 391–399 clear overflow and, unless underflow is wanted, underflow in one call. Keep errno handling and feupdateenv to restore the caller's environment and merge retained flags. Assumes successful operations and masked traps.

The [atan2 comparison](angle.c) matched on result bits, flags and errno in 524,288 comparisons per build including extreme ratios, subnormals and preset overflow or underflow. No seeded flags lost. On 1,024 positive pairs with independent significands in [1,2) and y scaled by 2^-128, the encoding gap exceeds the 53-binade dispatch threshold, so these inputs call atan2_accurate directly. All 48 timed pairs favored the trial. The four median baseline/trial ratios were **1.276–1.298×** (about 22% less time). Scaling x instead gave 1.027–1.165×. Comparable magnitudes gave 0.966–1.012×, including a slowdown. Measure the intended mix before adoption.

## 3. Defer the power guards

The binary16 trial saves only when the low eight exponent-operand encoding bits are zero, before is_exact because a fractional conversion can set inexact. Only S_2/S_3 can restore here. All 3,096,576 comparisons per build matched. With both arguments in [1,2) the ratios were 0.999–1.113×. Mixing in roughly half y=2 gave 0.955–1.136×. Treat this as exploratory.

For binary32 powf the analogous low-16-bit guard after the unit-base shortcut slowed all 48 mixed batches (0.905–0.934×). Of 2,408,448 comparisons per build, Clang v3 with errno support changed 18 result bit patterns. All selected the other quieted input NaN, with equal flags and errno ([payload replay](details.log)). No other differences observed. No powf pickup recommendation or numerical bug claim.

A targeted scan of implementation sources for fenv calls and register access also found weaker leads. Binary64 cbrt needs rounding information early and pow tracks exceptions across arithmetic. Moving a snapshot blindly is unsafe. An erfc underflow test could be investigated after its large-input bailout, but only that early exit stands to save the read. These are source observations, without timings or an exhaustive inventory.

## Replay and limits

Linux x86-64 under WSL, GCC 13.3 and Clang 18.1.3, x86-64 and x86-64-v3, CORE_MATH_SUPPORT_ERRNO off/on. See scripts for exact options. The comparison matrix used -O3, -frounding-math, -fno-fast-math, -ffp-contract=off, CORE_MATH_CHECK_INEXACT and additionally -fsignaling-nans for GCC. Four rounding modes and three initial flag masks (four for atan2). Comparisons are against the pinned implementation unless otherwise indicated. They cannot exclude common errors. Trapping configurations and other platforms remain untested.

Timings use round-to-nearest on one logical CPU on v3 only. Two warmups precede twelve paired batches alternating order. CLOCK_MONOTONIC_RAW includes loop and checksum cost. Ratios are medians of paired baseline ns/call divided by trial ns/call for each build, with ranges across the four builds. No claim about production frequencies or independent machines.

Use a clean pinned source tree SRC, PARENT pointing at src/binary64/hypot/hypot.c from a7efb970ffc10507f3b73b8a5352b19510ec8181, and a fresh absolute scratch directory W outside the source. Install MPFR/GMP development headers, Python 3 and both compilers first. Run here with CPU set to an available core (default 2). Respect local runner limits.

```bash
set -eu
mkdir -p "$HOME/.local/state" "$W"
python3 prepare.py "$SRC" "$PARENT" "$W/trial"
python3 angle.py "$SRC" "$W/angle"
bash strict.sh "$W/trial"
bash worst.sh "$SRC" "$W/trial" "$SRC/src/binary64/hypot/hypot.wc"
for cc in gcc clang-18; do
  for arch in x86-64 x86-64-v3; do
    for er in off on; do bash run.sh "$W/trial" "$cc" "$arch" "$er"; done
  done
done
bash payload.sh "$W/trial"
bash angle.sh "$W/angle"
```

In evidence.json, IDs 0–3 denote hypot, powf, powf16 and atan2. Each diff row gives ID, comparisons, changed bits, changed flags, changed errno and lost seeds. Triples rows give mode, hex seed, variant (0 parent, 1 base, 2 trial), count, wrong values, incorrect inexact, other flag mismatches and nonzero errno. Timing keys are ID-set, with pairs in baseline/trial order. Set 0 is comparable magnitudes, 1 and 2 are y=2 and mixed for powers or scaled y and scaled x for atan2. Raw diffs are generated only for replay. Use licensed packages for pickup.
