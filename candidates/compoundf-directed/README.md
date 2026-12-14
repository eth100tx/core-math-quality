# Binary32 compoundf can exit in directed modes

At [6d3ab8f9](https://gitlab.inria.fr/core-math/core-math/-/tree/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/src/binary32/compound), the accurate path calls exit(1) on 74 of 114 selected pairs in each directed mode. All 114 returned the expected result to nearest. The [cf87bbdc diff](https://gitlab.inria.fr/core-math/core-math/-/commit/cf87bbdc50770ba00103b2f4be312d995168e38b) added exactly four pairs, all among the 74. That revision is five first-parent steps before this pin. In (n, p) notation these are (90, 1), (108, −2), (126, 1) and (90, −3). The separate quiet-NaN to zero-exponent fix addresses a different case.

**Small repro.** In upward rounding, call cr_compoundf(0x1p+84f, 0x1p-1f) in a disposable process. The expected result is 0x1.000002p+42f. The process exits with the accurate-path diagnostic. The [candidate patch](compound.patch) handles only the stated family. [70 additional rows](additional.wc) are absent as exact ordered pairs in the pinned compoundf.wc. The membership test only covers literal ordered pairs in that file. No novelty claim is made.

The [pinned check.sh](https://gitlab.inria.fr/core-math/core-math/-/blob/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/check.sh) selects the worst-case test for compoundf and defaults to all four modes. The binary32 driver reads pairs and calls the function after setting the mode. A checked-in row is therefore a regression target, even while the function still exits. This is a direct isolated replay. The upstream CI outcome is unknown. The local MPFR 4.2.1 headers lack the mpfr_compound entry point required by the upstream reference, so this harness uses an exact base and mpfr_pow instead.

## Scope and argument

Write x = 2^n and y = p/2. Test n from 64 through 127, p in {1, −2, −3}, with integral k = n p/2 ≥ −147. No tested pair with n below 84 exits. Starting at n = 84, all three directed modes exit on the same 22 square roots, 44 reciprocals and 8 inverse three-halves powers. The patch only changes the accurate path for those 74 inputs.

For n ≥ 84 the exact value is 2^k times (1 + 2^−n)^y. The factor differs strictly from 1 in the direction of y. By the mean value theorem its distance is at most (3/2) 2^−n, below 2^−83. The relative half-gap from a binary32 power of two to the nearer halfway point is at least 2^−25, including subnormals. Replacing the correction by sign(y) times 2^−26 therefore preserves all four rounded values. The synthetic product is exactly representable in binary64. This argument concerns returned values in this family. Flags and errno are checked separately.

## Replay and evidence

Create the parent work directory first. Use a clean source tree at the pinned revision, Linux x86-64-v3, GCC 13.3, Clang 18.1.3 and MPFR 4.2.1. Use the repository's single-runner coordination and fresh work directories. Run [family.sh](family.sh) and [verify.sh](verify.sh) serially. The [harness](family.c) forks before each call so a library exit cannot hide later failures. It forms 1+x exactly at 256 bits and rounds MPFR pow to binary32 with subnormal handling. It also asserts agreement with the integer bit-step reference. Every exact value differs from the adjacent power of two, so the last conversion of the surrogate to float is deliberately inexact. The flag reference uses tininess after rounding with emin = −148 and mpfr_subnormalize. For k < −126 the result is tiny in all modes. For k = −126 the exact value is just below minimum normal, and only downward and toward zero are tiny after unbounded-exponent precision rounding. This gives 8 × 4 + 2 × 2 = 36 underflows. The existing accurate path sets ERANGE on tiny results here. The verification script checks errno independently using the observed Linux x86 constants for ERANGE, inexact and underflow. Use assertions enabled. A signal stops the harness. CSV modes 0 through 3 are nearest, upward, downward and toward zero. The JSON hashes identify the emitted CSV files. Bare compiler names identify originals and suffixed names identify patched builds.

```sh
timeout 300 bash family.sh "$UPSTREAM" "$WORK/original"
timeout 600 bash verify.sh "$UPSTREAM" "$WORK/patched"
python3 corpus.py "$UPSTREAM/src/binary32/compound/compoundf.wc" > "$WORK/extra.wc"
diff -u additional.wc "$WORK/extra.wc"
```

The [original output](original.csv) was identical for both baseline x86-64 compilers without errno support. Failure rows have no returned value. On the [patched builds](results.json), all 456 calls per build returned the reference bits and flags across both compilers, x86-64 and x86-64-v3, errno on and off. With errno enabled 36 calls per build recorded ERANGE. This is a limited test, with no full-corpus or performance claim. The branch still exits for any unhandled ambiguity outside its guard. Check for a broader upstream fix before adopting this workaround.
