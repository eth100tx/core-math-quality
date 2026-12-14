# expf16, sinf16 and logf16 at 6d3ab8f9 (December 14)

**A signaling NaN can miss invalid, and a quiet NaN can raise it.** These are exception differences in the tested builds. Both old and patched functions returned quiet NaNs on all NaN inputs. No wrong finite result is alleged.

[Source pin 6d3ab8f9](https://gitlab.inria.fr/core-math/core-math/-/tree/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/src/binary16) · [Tested patch](nonfinite.patch) · [Comparison](check.c) · [Results](results.json)

## Reproducers

Use the raw unsigned binary16 encoding. Clear flags, call the indicated function, read the flags immediately and inspect the result bits before formatting any floating-point value. The counts below are per rounding mode per build. They were identical on GCC 13.3 and Clang 18.1.3 with x86-64 and x86-64-v3 targets.

| Build | Function and input | Observed before the patch | Scope per mode |
|---|---|---|---|
| errno off | expf16(0x7c01), signaling | Invalid absent | 31 missing |
| errno off | expf16(0xfe01), quiet | Invalid raised | 496 extra |
| errno on | expf16(0x7e00), sinf16(0x7e00), quiet | Invalid raised | All 1,024 quiet NaNs in each function |
| errno on | logf16(0xfe00), quiet | EDOM written, no invalid | All 1,023 negative NaNs write EDOM, including signaling inputs |
| errno on | expf16(±infinity) | ERANGE written | Both signs |

The reference for NaN inputs is a quiet NaN with invalid exactly for signaling inputs and no other exception. Bit 9 distinguishes quiet from signaling once the exponent is all ones and the fraction is nonzero. The errno proposal is to preserve the caller's sentinel for NaNs and exp of infinities. It is a separate policy choice. No payload or sign preservation requirement was imposed.

No other binary16 functions were checked. The errno-enabled paths compare NaNs in the exp and sine range checks. With errno enabled the range checks can themselves raise invalid on signaling inputs before a lookup, masking missing exceptions. The exp tables also contain a mix of quiet and signaling entries. The replay identifies affected inputs without attributing a compiler bug. The builds use -O2 -frounding-math -fno-fast-math -ffp-contract=off -fno-builtin. Native AVX512-FP16 arithmetic was outside this test.

## Candidate and regression check

Handle NaNs using the encoding before table lookups or range comparisons. Arithmetic on the original input quiets signaling NaNs in these builds. The exp path also returns directly for both infinities. The candidate leaves the negative infinity errno behavior of log unchanged. It does not measure performance.

All 65,536 encodings were compared before and after, in nearest, upward, downward and toward-zero rounding, for each function in each build. The patched NaN checks passed. Every finite input kept identical result bits, exception flags and errno. Infinity results and flags stayed identical. The only infinity errno change was in exp. The log of negative infinity continues to set EDOM in the errno build. This is a domain case. This comparison cannot detect a shared finite error. It does not establish behavior on other platforms or compilers.

The [binary16 test driver](https://gitlab.inria.fr/core-math/core-math/-/blob/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/src/binary16/support/check_exhaustive_uni.c#L326-456) checks signaling NaN quieting but has no explicit FE_INVALID assertion at this pin. Its special loop starts at 0x7c01. The full loop still visits infinities and zeros. A useful separate test would assert invalid immediately after each NaN call, with both signs and both errno settings, and demonstrate detection by deliberately dropping and adding invalid. Check the function contract before generalizing that test.

## Replay

With an exact upstream checkout, Bash, Git, GCC, clang-18 and GNU coreutils on a qualified Linux x86-64-v3 host, hold the normal single-runner lock and run under the remaining budget. Use a fresh absolute work path. The [replay script](compare.sh) uses [source hashes](sources.sha256). It copies and verifies three files before patching the copies.

```sh
timeout 600 bash compare.sh "$UPSTREAM" "$WORK"
```

Output rows identify functions 0 exp, 1 sin, 2 log and modes 0 nearest, 1 upward, 2 downward, 3 toward zero. The harness tests the expected flags on NaNs and compares finite values, flags and errno to the unmodified source. Review the old counts and infinity errno columns separately. The script requires the patched NaN checks, unchanged finite comparisons and unchanged infinity values and flags. Check the original counts against results.json as a positive control. Assertions must remain enabled. Each build has twelve rows, three functions times four modes.

This is a tested candidate. Check for superseding changes before adoption.
