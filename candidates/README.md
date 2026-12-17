# Patch and witness candidates

See [patch licensing and application](../docs/PATCHES.md) and the
[December 14 licensed copies](2026-12-14-licensed/README.md).

| Candidate | Type | State |
|---|---|---|
| [Exact hypot and atan2 flag handling](2026-12-16-fenv/README.md) | Historical patches | [atan2 adopted exactly and hypot fixed separately](../weekly/2026-12-17-adoption/REPORT.md). Neither needs applying. |
| [Compoundf directed modes](compoundf-directed/README.md) | Historical patch and 70 additional pairs | All 70 rows added upstream. Different implementation, functional replay pending. |
| [Binary16 nonfinite inputs](binary16-nonfinite/README.md) | Historical patch | Upstream changed expf16. Recheck the remaining cases separately. |
| [Tangent reduction bound](../weekly/2026-12-13/tan-comments.patch) | Comment patch | [Exact counterexample and revised bound](../weekly/2026-12-13/REPORT.md). Witness adopted, comment proposal retired. |
| [Tangent internal regression](tan-set-dd-regression/README.md) | Tested helper harness | Two minimal internal fixtures and 9,637 pairs; both minimal fixtures excluded at the December 13 caller. |
| [Exact pow(x,3/2) references](pow-three-halves/README.md) | Reference certificates | 644 finite inputs; restricted native comparison passed on December 13. |
| [Compact hypot table verifier](hypot-compact-table/README.md) | Reusable reference/checking artifact | 160 supplied rows independently checked; completeness and native exhaustive replay remain open. Not an upstream patch. |
| [asin signed-index comments](../weekly/2026-11-09-asin/asin-signed-index.patch) | Two comment corrections | Documented upstream with revised wording and named constants. [Upstream change](https://gitlab.inria.fr/core-math/core-math/-/commit/7f0987882e2412620af1da1f9dc9b909fdc88aed) · [November 9 certificate](../weekly/2026-11-09-asin/REPORT.md). |
| [sine preprocessor space](sin-preprocessor-space/README.md) | One-character build fix | Adopted upstream; [November 8 byte comparison and Clang corpus](../weekly/2026-11-08/REPORT.md). |
| [Near-one log proof](../weekly/2026-11-08/LOG.md) | Polynomial and stopping-test certificates | Three arithmetic graphs; fallback excluded. |
| [hypot midpoint minus one](../weekly/2026-11-08/HYPOT.md) | [16 optional regression rows](../weekly/2026-11-08/hypot-below.wc) | [Added to the upstream corpus](../weekly/2026-11-09/REPORT.md), including swaps. |
| [hypot midpoint plus one](hypot-midpoint-plus-one/README.md) | Exact near-midpoint regression inputs | [Added to the upstream corpus](../weekly/2026-11-09/REPORT.md), including swaps. |
| [cosine sign bookkeeping](cos-sign-bookkeeping/README.md) | Swap-bit definition and total-sign identity | [Incorporated in the published PDF](../weekly/2026-11-09/REPORT.md). The [subsequent TeX revision](https://gitlab.inria.fr/zimmerma/core-math-proofs/-/blob/43c9a83bc6d15f96d2886dee543b5523ebf30394/cos/cos.tex#L744-756) also incorporates the corrected swap condition and total-sign identity. |
| [cosine proof errata](cos-proof-errata/README.md) | Algorithm/sign/domain and supplied-corpus clarifications | Partially adopted October 30; preserve original patch, use focused reconciliation rather than reapplying it. |
| [asin unsigned gap](asin-unsigned-gap/README.md) | Optional portability cleanup | Adopted at the October 29 pin; [source verification](../weekly/2026-10-29/ASIN-ADOPTION.json). Historical GCC/Clang tests retained. |
| [rsqrt reciprocal range](rsqrt-underflow-range/README.md) | Spurious-underflow regression | Adopted upstream; [October 25 verification](../weekly/2026-10-25/REPORT.md). Candidate directory preserves historical evidence. |
| [exp fast allowance](exp-fast-allowance/README.md) | Historical wrong-value failure | Adopted upstream; [October 25 verification](../weekly/2026-10-25/REPORT.md). Candidate directory preserves historical evidence. |
| [exp FastTwoSum model](exp-fasttwosum-model/README.md) | Directed-rounding model correction | Four corrected Gappa certificates; conditional, not full correctness |
| [log2 sign step](log2-sign-step/README.md) | Source equivalence | Semantic correction accepted upstream; October 18 verified |
| [sinh mask width](sinh-mask-width/README.md) | Restore int64_t | Accepted upstream; October 18 verified |
| [exp derivative bound](exp-derivative-bound/README.md) | Proof calculation | Corrected bound adopted upstream; current hull bound rechecked |
| [sine errno name](sin-errno-name/README.md) | Build fix | Accepted upstream; October 11 verified |
| [sine proof references](sin-proof-models/README.md) | Three model corrections | Accepted upstream; October 11 verified |
| [asinpi domain witness](asinpi-domain-witness/README.md) | One .wc row | Accepted upstream; October 11 verified |

Each directory records the exact base and limits. Apply patches only to a
disposable checkout at the stated base. The workbench never pushes upstream.
Its MIT license does not replace upstream rights in source-derived hunks.
