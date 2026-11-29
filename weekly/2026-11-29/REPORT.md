# November 29 · tangent boundary regressions and exact pow references

The already-corrected tangent conversion helper passes the targeted regression checks, and a new exact pow(x,3/2) reference sample is reproducible. No new numerical failure or compiler defect was established. These results cover internal helper inputs and reference arithmetic, not the health of the entire library.

## Tangent: protect the corrected boundaries

At implementation `b464d7d0280f4c5091b8d2fff80b6cb03ab1d37f`, tan.c is byte-identical to November 22. The new harness checks **9,637 internal word pairs** in RN/RD/RU/RZ at GCC 13.3 and Clang 18.1.3, O0 and O2: **154,192 helper observations**. All four configurations produce identical outputs, satisfy the exact high/low reconstruction predicates, observe zero exception masks and retain the errno sentinel. Those last observations apply only to this helper.

The pairs `(c1,c0)=(0,1)` and `(0,0x8000000000000001)` give `(h,l)=(2^-128,0)` and `(2^-65,2^-128)`. The largest sampled truncation error is `(2^22-1)*2^-128`, strictly below 2^-106. An intentionally unguarded shift is rejected by UBSan, and an intentionally changed low exponent is rejected by exact reconstruction. These are constructed controls, not historical checkouts. **No public tan input reaching either helper tuple has been established.** This finite regression does not prove the helper for all pairs or the whole function. Last week's full Clang corpus result retains its date and was not rerun. [Candidate and reproduction](../../candidates/tan-set-dd-regression/README.md) · [Receipt](set-dd.json)

## Pow: exact certificates before a native adapter

The bounded positive-normal slice fixes y=3/2 and samples x in [2^-100,2^100]. All **644 certificates / 2,576 mode results** agree with direct 53-bit MPFR pow and sqrt of an exact 160-bit cube. Independent integer decoding verifies neighboring squares and exact midpoint comparisons. The sample contains 107 exact results, 531 non-ties and six exact midpoint ties split evenly between tie parities. A wrong-neighbor control is rejected.

This is a fixed-exponent reference slice, **not execution or qualification of CORE-MATH pow**. No hardware flags or errno result is claimed. Full current pow.wc acquisition was stopped after a bounded unsuccessful attempt; membership and added coverage are unknown. There is no new bivariate bug, completeness or novelty claim. [Certificates, independent checker and MPFR reproducer](../../candidates/pow-three-halves/README.md) · [Receipt](pow-reference.json)

## Adoption and upstream scope

All **32 previous ordered hypot rows** remain in the current pinned corpus. The cosine sign identity and asin signed-index comment remain present. Full sine/cosine proof and asin implementation bytes match the prior report; earlier scoped evidence retains its original date. There is no new sine numerical or proof result.

Recent upstream work includes binary32 atan2 accuracy corrections and binary64 atan2 corpus/generator additions; we do not infer a binary64 failure from the binary32 fixes. The full changed atan2 corpus and stage coverage were not checked. The new compiler note concerns binary128 tangent performance and was not independently reproduced. Recent proof changes are exp analysis (paused here) and tanh reference bookkeeping, not a new proof validated by this run.

Complete pinned trees identify **104 implementation paths and 29 proof paths** changed since the last full review; since the last scoped weekly report, 15 implementation and two proof paths changed. Detailed review remains incomplete and the global review watermarks do not advance. Routine coverage, exp work and unrelated campaigns remain paused or excluded. [Full path inventory, dispositions, hashes and adoption](SOURCE-REVIEW.json)

## Next improvements

| Next pickup | Status, artifact and next action |
|---|---|
| 1 · Tangent helper regressions | **Tested artifact:** [harness and two minimal internal fixtures](../../candidates/tan-set-dd-regression/README.md). P11 closes its finite regression deliverable. P13 next inspects caller reachability before any bounded public-input search; no public witness is claimed. |
| 2 · Exact pow(x, 3/2) | **Tested reference:** [644 certificates and independent checker](../../candidates/pow-three-halves/README.md). P3 advances to a restricted native comparison with four modes and separate flags/errno observations; the reference alone is not native qualification. |
| 3 · Hypot completeness | **Blocked:** P12 still needs the original census generator and raw exclusions/native receipts. No repeated search or request this week. Supplied-row verification remains available; completeness remains open. |

These are two reusable checking artifacts and a blocked dependency task, not three upstream PRs. No upstream issue, PR or push was made. The next Sunday review will reconcile intervening maintainer work before spending one unary and one bivariate task budget. [Maintained roadmap](../../ROADMAP.md)
