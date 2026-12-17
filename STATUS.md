# Current status

**December 17 adoption check.** Upstream applied the atan2 patch exactly. The separate hypot fix passed the optional inexact replay at 2c5c3189. [Source comparison and results](weekly/2026-12-17-adoption/REPORT.md). Both December 16 proposals are retired.

**December 16 focused review.** At 97a2730c, exact hypot(3,4) sets FE_INEXACT in the optional inexact build. The [two tested proposals](candidates/2026-12-16-fenv/README.md) cover this regression and a workload-specific atan2 improvement. [Results and limits](weekly/2026-12-16-fenv/REPORT.md). Check adoption on December 20.

**December 14 focused check.** Four new compoundf corpus entries still exit in directed modes at 6d3ab8f9. [74 affected pairs and scoped repair](candidates/compoundf-directed/README.md) · [Binary16 flag and errno candidate](candidates/binary16-nonfinite/README.md). The [December 20 queue](ROADMAP.md) replaces the tangent comment follow-up. The last complete weekly scan remains December 13.

**December 13.** All 53 prior pow overflow cases now pass in the tested builds. The large tangent reducer cannot reach either zero-high-word fixture at this pin. A [comment correction and verified example](weekly/2026-12-13/REPORT.md) preserve the final reduction budget.

**December 1 adoption.** Both static-const patches and all 20 contributed pow inputs are upstream. The December 13 report completes the focused replay. [Source verification and limits](weekly/2026-12-01-adoption/README.md).

**November 30 requested follow-up.** The new pow underflow fix passes the supplied cases; overflow failures remain with 20 additional exact transforms. Two binary16 atan2 one-run witnesses and a 25-declaration static-const patch are available. [Evidence and limits](weekly/2026-11-30-followup/REPORT.md).

**November 29.** Tangent internal helper regressions pass across four builds; 644 exact pow reference cases pass four-mode MPFR cross-checks. No new native pow qualification or public tan reachability claim. [Weekly report](weekly/2026-11-29/REPORT.md) · [Next work](ROADMAP.md)

**November 22.** Updated tangent passes its full Clang corpus in four modes. All 160 supplied hypot families pass an independent replay, with completeness explicitly open. Clang v3 asin fast/off objects are identical; no new range proof. [Weekly review](weekly/2026-11-22/REPORT.md) · [Next proposals](ROADMAP.md)

**November 15.** The contracted GCC v3 asin graph satisfies both range premises. All 6,912 sampled hypot generator pairs matched at equal serial budgets. The next bivariate task is the recovered compact table. [Weekly review](weekly/2026-11-15/REPORT.md) · [Next proposals](ROADMAP.md)

**November 14 planning.** See the [roadmap](ROADMAP.md) for the next three proposals, the upstream cosine TeX update and the received bivariate transfer. Independent archive replay remains open.

**November 10.** Upstream documented the signed index range −32 ≤ jt ≤ 32 in a comment and named the three constants used to approximate π/64. The November 9 certificate remains bound to its recorded source hash. [Upstream change](https://gitlab.inria.fr/core-math/core-math/-/commit/7f0987882e2412620af1da1f9dc9b909fdc88aed) · [Certificate and scope](weekly/2026-11-09-asin/REPORT.md).

**November 9 asin follow-up.** The strict four-mode model bounds both refinement indices to 0–32 and the high-part biased exponent to at least 997. [Range proof, two-line comment patch and compiler checks](weekly/2026-11-09-asin/REPORT.md).

**November 9.** All 32 hypot rows are in the upstream corpus. The published cosine PDF incorporates the sign correction. The public TeX branch still shows the earlier wording. [November 9 verification](weekly/2026-11-09/REPORT.md).

**November 8: upstream sine fix verified; three near-one log operation graphs certified for the early return; eight below-midpoint hypot pairs pass.** [Report and pickup files](weekly/2026-11-08/REPORT.md). Next: asin range premise and one exact pow reference design. Cosine follows changed evidence only.

**November 1: a sine build regression has a tested one-space patch; changed log/tanpi checks and eight exact hypot regression pairs pass.**
[Weekly report and precise limits](weekly/2026-11-01/REPORT.md).
The cosine sign candidate remains open; no duplicate numerical campaign.
Next primary proof task is log's new near-one path. Asin's remaining range/ABI
premise is explicitly deferred, not closed. Exp/routine coverage remain paused.


**October 30: most cosine proof corrections are adopted; one new sign-definition typo has a focused follow-up.**
[Reconciliation and exact check](weekly/2026-10-30/REPORT.md). Source, build, harness
and corpus identities match the prior tested inputs; October 29 measurements are
retained without rerunning. Commented proposals and completeness remain open.


**October 29: requested cosine tests pass; the proof needs corrections.**
[Review and proposed proof patch](weekly/2026-10-29/REPORT.md). Full pinned
GCC coverage is 171/172 lines and 43/44 arcs; no fallback unreachability claim.
Asin unsigned-gap cleanup is now adopted upstream. Specific cosine coverage
was requested; routine all-function coverage and exp work remain paused.
Substantive requests are worked when read under [the revised daily flow](docs/DAILY.md);
Sunday remains the periodic repository scan.


**October 26 follow-up: the scaled sine kernel passes exact polynomial/Gappa checks and full normal/forced GCC/Clang corpus runs; an optional asin portability patch passes; the restricted hypot domain cost is quantified.**
[Focused report and limits](weekly/2026-10-26/REPORT.md). Exp and routine coverage are paused.

**October 26: the restricted hypot certificate verifier and Linux adapter are
implemented and qualified on 18 fixtures in four modes under GCC/Clang.**
[Qualification and limits](docs/HYPOT-QUALIFICATION.md). No full-corpus/search,
completeness or imported-archive claim; the missing transfer package remains open.

**October 25: the previously reported exp value error and rsqrt underflow-flag
regression are fixed in the tested master revision. A focused asin corpus check
also passes; broader source/proof review remains incomplete.**

- [October 25 fix report](weekly/2026-10-25/REPORT.md), [prior per-file pending work](weekly/2026-10-25/SOURCE-REVIEW.json); [October 26 scoped follow-up](weekly/2026-10-26/REPORT.md).
- [Next three improvements](IMPROVEMENTS.md): cosine proof/census reconciliation, remaining asin range premises, and bounded hypot certificates. Exp work is paused from October 26. The [first certificate specification](docs/HYPOT-CERTIFICATE-SPEC.md) is a design artifact, not an executed bivariate campaign.
- exp/rsqrt: GCC 13.3 and Clang 18.1.3 baseline x86-64, four modes, contraction off, errno enabled; finite tests, not correctness proofs.
- asin: the new unsigned-gap candidate and original-source sanitizer corpus checks pass GCC/Clang; whole-function range preconditions and Windows/32-bit qualification remain open.
- Routine coverage work is **paused**. exp10 remains parked; October 18 measurements retain their original date and scope. No new ranking.
- Both source patches and witness rows are now upstream; [candidate adoption status](candidates/README.md). The conditional exp proof-model proposal remains unadopted.
- [Hypot pilot proposal—not run](docs/BIVARIATE-PILOT.md); prior-archive import remains pending; restricted Linux qualification is complete. [Weekly index](weekly/README.md).
