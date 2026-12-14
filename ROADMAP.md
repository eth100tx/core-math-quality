# CORE-MATH quality roadmap

Each Sunday we ask which small changes would help a maintainer next week, and which longer-term gap those changes would close. The [ranked queue](config/improvements.json) owns priority and budgets. The [candidate index](candidates/README.md) links available patches and adoption evidence. This page tracks the outcomes beyond any one patch.

## Proposals for December 20

| Next pickup | Status, artifact and next action |
|---|---|
| 1 · Compoundf | [Directed exits, patch and 70 additional pairs](candidates/compoundf-directed/README.md). Check whether upstream handles the whole restricted family. |
| 2 · Binary16 | [NaN flags and errno](candidates/binary16-nonfinite/README.md). Compare any replacement with the eight tested builds. |
| 3 · Shared tests | [Probe](candidates/binary16-nonfinite/check.c). Add a focused invalid check and demonstrate missing and spurious invalid separately. |

P16 takes the bivariate slot if the source changes. P17 feeds the P15 primary checker task. Defer the binary64 switch matrix and broader P14 normal-boundary pow work. P12 still lacks the original hypot census generator and raw exclusions. The [tangent witness and FIXME](https://gitlab.inria.fr/core-math/core-math/-/commit/9aa5d75e) are upstream. Retire the old comment proposal pending a replacement reducer.

## Longer-term outcomes

| Outcome | Verified starting point | Next milestone and decision |
|---|---|---|
| Preserve valuable regressions as special tests get cheaper | Both sets of hypot midpoint inputs, 32 ordered rows in total, entered the upstream corpus. [Membership check](weekly/2026-11-09/REPORT.md) | P7 found identical sampled serial streams at equal budgets. The tgamma tiny-branch input and its two neighbors already occur in the corpus. Retire both proposed additions. |
| Know which proof assumptions hold in the shipped code | The strict asin caller bounds are closed at their pinned source. Upstream incorporated revised comments. Three near-one log evaluation graphs have scoped evidence. [Asin adoption](candidates/README.md) · [Log certificate](weekly/2026-11-08/LOG.md) | P8 binds the contracted GCC 13.3 v3 graph. P9 found identical Clang fast/off objects; no further range-transfer claim. P11 delivered tested internal fixtures; P13 excludes both fixtures at the December 13 pin. Recheck if the table or caller changes. For cosine, distinguish adoption of the sign correction from independent reproduction of the exceptional-input census. Reopen the latter when a replayable enumeration with its input bounds and exclusions becomes available. |
| Make hard bivariate cases independently reproducible | A restricted Linux hypot adapter has passed qualification. All ten files listed in the October transfer manifest now match their original SHA-256 digests. [Qualification and controls](docs/HYPOT-QUALIFICATION.md) · [Archive replay milestones](IMPROVEMENTS.md#bivariate-expansion-and-team-use) | P10 independently checked all 160 supplied rows and published a self-contained reference replay. P12 records the missing original census/native dependencies. Regenerating the completeness census is a separate milestone. Then refresh angular and pow corpus membership at a selected pin. Compare angular stage hits with the full same-build corpus before claiming an addition. P3 now has 644 certified fixed-exponent reference inputs, including exact ties. Restricted native value checks passed on December 13. Flag preservation is next. |

## Decisions feeding the next review

**December 13.** Retire the previous overflow finding on the tested inputs. Keep tangent helper fixtures as internal tests. [Bounds and limits](weekly/2026-12-13/REPORT.md)

**December 1 adoption.** Retire the two static-const patch pickups: both are upstream, along with all 20 pow input rows. Recheck the remaining overflow regressions against the new conversion guard and later pow changes before the 644-case native milestone; source adoption alone does not close numerical replay. [Receipt and limits](weekly/2026-12-01-adoption/README.md)

**November 30 requested follow-up.** Confirmed adoption of the supplied pow underflow fix at 457b0640; retain the overflow regressions for the next upstream revision. P3 keeps one bivariate slot; its 644-case native milestone remains open. The static-const patch is ready for maintainer consideration, with adoption to check at the next Sunday review. The atan2 result is complete only for its finite small window. [Details](weekly/2026-11-30-followup/REPORT.md)

**November 29.** Closed P11 finite internal regression with public reachability unresolved (P13). P3 exact reference milestone passes; advance to a restricted native adapter. P12 remains blocked. Previous hypot/cosine/asin adoption retained at the new pins. [Dated review](weekly/2026-11-29/REPORT.md)

**November 22.** P10 closed for supplied-table soundness and finite reference cross-checks. P9 stopped at identical Clang objects. The new upstream tangent fix passed the full pinned Clang corpus; helper-branch reachability remains a useful bounded regression question. Prior hypot rows and cosine/asin adoption are retained. [Dated review](weekly/2026-11-22/REPORT.md)

**November 15.** Closed P7 for the sampled generators and P8 for the recorded GCC graph. Selected P10 for independent table replay. [Dated review](weekly/2026-11-15/REPORT.md)

**November 14 planning checkpoint.** Upstream implementation [018fa97c](https://gitlab.inria.fr/core-math/core-math/-/commit/018fa97cbdacf59924b899a9dfa422d532cb2bb7) reduces binary64 tgamma special checks. This adds a possible follow-up to P7. The cosine [TeX change](https://gitlab.inria.fr/zimmerma/core-math-proofs/-/blob/43c9a83bc6d15f96d2886dee543b5523ebf30394/cos/cos.tex#L744-756) now gives both the corrected swap condition and the total-sign identity. Retire the sign-bookkeeping proposal. The proof branch has also advanced [its tan divdd analysis](https://gitlab.inria.fr/zimmerma/core-math-proofs/-/commit/08b804138d9e39b507522762c5b0df5e1b0b1478). Inventory it in the Sunday scan before considering overlapping proof work. This planning check leaves the full weekly scan and its review baseline intact.

The [planning evidence](weekly/2026-11-14-planning/PLANNING.md) identifies the files and revisions checked. Exp and routine coverage remain [parked](IMPROVEMENTS.md#paused-work) until the authorized scope changes. The [Sunday runbook](RUNBOOK.md#weekly-improvement-candidates) defines how to update this roadmap and publish its dated decisions.
