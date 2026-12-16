# Two independent flag-handling patches

**Start with [hypot.patch](hypot.patch).** With CORE_MATH_CHECK_INEXACT, (3,4) returns 5 but raises FE_INEXACT in all four modes. The fix takes an earlier snapshot only in that build. The pinned MPFR driver passed 265,648 checks per mode with this change on GCC v3. There may be a cost to saving earlier.

**Benchmark [atan2.patch](atan2.patch) on your inputs.** It removes a redundant test and combines two exception clears. On the tested v3 builds the extreme-ratio set near 2^-128 took about 22% less time. Similar magnitudes showed no consistent gain. Assumes successful fenv operations and masked traps.

[Reviewed results, controls and replay](https://github.com/eth100tx/core-math-quality/blob/7a129c7c3c1f951184cf7c6dd5888aee0ba4224e/weekly/2026-12-16-fenv/REPORT.md) · [Raw diff hashes and measurements](https://github.com/eth100tx/core-math-quality/blob/7a129c7c3c1f951184cf7c6dd5888aee0ba4224e/weekly/2026-12-16-fenv/evidence.json) · [Packaged file hashes](SHA256SUMS.json)

Both proposals target [97a2730c](https://gitlab.inria.fr/core-math/core-math/-/commit/97a2730c0796f8f3a5869f23d922eaf7c748ad41), also the current pin checked December 16. Raw and packaged diffs passed git apply --check separately on the base files and independent current downloads. All applications produced the exact tested bytes. Opus 5.5 independently reviewed the reasoning, diffs and test scope. These are bounded tests. No upstream adoption or full proof is claimed.

## Apply one in a clean disposable CORE-MATH checkout

Set PATCH to the absolute path of the selected download and verify its SHA-256 above.

```sh
test "$(git rev-parse HEAD)" = 97a2730c0796f8f3a5869f23d922eaf7c748ad41 &&
test -z "$(git status --porcelain)" &&
git apply --check "$PATCH" &&
git apply "$PATCH" &&
git diff --check
```

The [MIT license](https://github.com/eth100tx/core-math-quality/blob/7a129c7c3c1f951184cf7c6dd5888aee0ba4224e/LICENSE) covers original changes and test inputs. Git skips the patch preamble. Retain its copyright and permission notices with copies or substantial portions, for example in accompanying distribution notices. Keep the existing upstream headers intact.
