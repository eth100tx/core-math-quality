# December 1 source-adoption check

At upstream `4531625f19bbc37c122cb3a6d3084c00db98a70a`, the [25-declaration scalar static-const patch and separate pow sign-array patch](../2026-11-30-followup/REPORT.md) are adopted. All 20 contributed pow regression inputs were added.

- Scalar patch: [ffe7931](https://gitlab.inria.fr/core-math/core-math/-/commit/ffe7931e1b016bbf74cb15d982e22e84b8c7acea). Removed/added lines match the proposed patch in all 11 files.
- Sign array: [f1bce45](https://gitlab.inria.fr/core-math/core-math/-/commit/f1bce457adefb0d67cc373f92129c7718507dd02). The proposed `static const double cs[]` declaration is present in the source delta.
- Regression inputs: [c8f7570](https://gitlab.inria.fr/core-math/core-math/-/commit/c8f7570f1593db658cd18adcbec0e3632ea71d45). All 20 exact input pairs match added corpus rows after hexadecimal-value normalization.

Upstream also added bounds checks before the reported `exact_pow` conversion in [7551946](https://gitlab.inria.fr/core-math/core-math/-/commit/7551946542c3b4505647fe64f5855417b50acf71). Further pow changes followed. Fresh numerical replay at `4531625` remains pending for the December 6 review; no claim that the earlier failures now pass is made here.

[Receipt](ADOPTION.json). The complete GitLab comparison from `457b0640` to `4531625` reports no timeout or collapsed/oversized diff. This is a source-adoption check, not new correctness, flags/errno, performance, full-corpus or full-review qualification. Previous numerical evidence retains its original source pins. Independent Claude Opus 5.5 reviewed the proposed plan, wording and supplied evidence; the operator checked the line and input matches. Global review watermarks are unchanged.
