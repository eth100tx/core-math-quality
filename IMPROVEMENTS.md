# Three priorities, with evidence and follow-through

**Goal: make the library easier to trust and maintain by delivering small,
independently checked fixes, regression inputs and proof obligations that the
team can act on.** Passing tests alone is useful maintenance, but it is not the
whole weekly output. A review should also say what improvement comes next and
what would count as finishing it.

[Longer-term outcomes and next-week proposals](ROADMAP.md) · [Independent strategy/design review and dispositions](docs/IMPROVEMENT-REVIEW.md).

## Close the loop on earlier proposals

At implementation `0ce0cbc15935e24c656280e5a46c34e89f301b7a`, **two of the three
October 18 patch proposals are adopted**. No upstream PRs were opened by this
workbench.

| Proposal | Current disposition | Evidence |
|---|---|---|
| rsqrt high-binade underflow fix | Adopted; witness added; fresh old/new checks pass | [upstream commit](https://gitlab.inria.fr/core-math/core-math/-/commit/304b681add2ad392274005b5f423a1609afcd4c6), [verification](weekly/2026-10-25/REPORT.md) |
| exp fast-path allowance | Adopted; witness added; fresh old/new checks pass | [upstream commit](https://gitlab.inria.fr/core-math/core-math/-/commit/84fef47b7c7759ef389d370cb1f20d645062f7b4), [verification](weekly/2026-10-25/REPORT.md) |
| exp directed FastTwoSum proof model | Open, unadopted at proof `3ec3c827eb3b0c4849ad2f47da20ec68dadf8482`; conditional bounds only | [candidate and limits](candidates/exp-fasttwosum-model/README.md), [current reconciliation](weekly/2026-10-25/SOURCE-REVIEW.json) |

Refresh this disposition against the exact implementation/proof branch before
calling an item open, adopted, superseded or withdrawn. Do not keep applying an
old patch after its source has changed. Adoption describes matching source and
tests, not a claim about who originated a change.

## Paused work

**Exp work (former P1) is paused from October 26 to avoid duplicate effort.**
The [previous card](weekly/2026-10-26/PAUSED-EXP.json) and all historical adoption/candidate evidence are retained. Do not select further exp work until the pause is lifted. Routine coverage remains paused too.

## Current ranked improvement proposals

P2 closed for the strict operation graph on November 9. [Range proof, two-line comment patch and compiler checks](weekly/2026-11-09-asin/REPORT.md). Cosine source synchronization and census evidence remain on watch until the underlying material changes.

[November 8 results](weekly/2026-11-08/REPORT.md): P6 closes for the three stated log evaluation orders; other compilation patterns and the accurate fallback are not certified.

| Next pickup | Status, artifact and next action |
|---|---|
| 1 · Tangent helper regressions | **Tested artifact:** [harness and two minimal internal fixtures](candidates/tan-set-dd-regression/README.md). P11 closes its finite regression deliverable. P13 next inspects caller reachability before any bounded public-input search; no public witness is claimed. |
| 2 · Exact pow(x, 3/2) | **Tested reference:** [644 certificates and independent checker](candidates/pow-three-halves/README.md). P3 advances to a restricted native comparison with four modes and separate flags/errno observations; the reference alone is not native qualification. |
| 3 · Hypot completeness | **Blocked:** P12 still needs the original census generator and raw exclusions/native receipts. No repeated search or request this week. Supplied-row verification remains available; completeness remains open. |

P13 has the primary unary slot; P3 retains the bivariate slot. P12 is dependency-blocked. [November 29 results](weekly/2026-11-29/REPORT.md)

The [machine-readable queue](config/improvements.json) owns status, next action,
budget and checkpoint. These are three real proposals, **not a quota of three
new bugs or patches every week**. Reprioritize when evidence or upstream changes
justify it. Replace closed cards with the next eligible task. If fewer than three
are useful, say so; never fill a slot with an invented finding.

The [November 1 deferral](weekly/2026-11-01/DEFERRED-IMPROVEMENTS.json) predates the strict asin result. Other ABIs remain deferred. P8 closed for one GCC graph. P9 closed at identical Clang objects, without a new range proof. P10 supplied-table replay is complete; missing census/native dependencies remain P12.

## Weekly acceptance and limits

- Lead with scoped health and material adoption changes; keep failure values,
  compiler bugs, source UB and proof gaps distinct.
- Show three ranked improvement slots, each with a status, this week's change
  and next deliverable. An unchanged item gets one short line and a link, not a
  repeated request to maintainers. Planned work is not a tested patch.
- Aim for at least one substantive, evidence-backed improvement: a reproduced
  witness, checked certificate, resolved obligation, qualified component or
  adopted fix. A precise new blocker can be useful, but rediscovering the same
  missing dependency or changing a status label is not progress. Report a quiet
  week honestly.
- Default budget: **four CPU-hours and two wall-hours total per weekly science
  run**, including acquisition/build/review-support execution. Pick one primary
  review card and at most one bounded bivariate task, run serially under existing
  locks. Individual cards are capped more tightly; reserve budget for failures.
  Record measured child CPU and conservative overhead, and never silently raise
  limits. External model inference is recorded separately where available.
- Coverage remains parked under current scope. No new census or arc backlog is
  required to fill an improvement slot. Keep dated historical evidence intact.
- Stop/reassess a card when its selected source changes, a prerequisite fails,
  a negative control fails, or its cap is reached. Preserve partial evidence;
  source refresh is not permission to skip unreviewed changes.

## Bivariate expansion and team use

Hypot goes first because, in a restricted normal positive domain, exact integer
comparisons can decide its rounding without trusting the candidate generator.
The [specification](docs/HYPOT-CERTIFICATE-SPEC.md) and [implemented verifier with
Linux qualification](docs/HYPOT-QUALIFICATION.md) are available now. The listed
fixtures qualify the setup; they do not prove a complete family or discover new
hard cases.

The October transfer passed manifest verification on November 14. Review and import angular and pow certificates and refresh corpus
membership at the selected pin. Compare atan2/atan2pi stage behavior with the full
pinned corpus before claiming added stage coverage. Preserve mixed/negative
search results and choose a different pow hypothesis instead of enlarging an
unchanged search. The compact table now has independent row and finite-reference checks. Other archived calculations, native exhaustive replay and completeness claims remain unverified by this workbench.

Any team member or AI can select a queue ID, read the linked acceptance criterion,
run a bounded task, and contribute its verifier, witness or candidate plus a
receipt. New platforms need their own qualification; historical Windows runs
do not qualify Linux, macOS or another compiler. Keep the 25-function unary
population separate. Publishing here never implies an upstream merge.
