# December 14 patches and regression inputs

**For historical replay only.** Both diffs apply at
[6d3ab8f9](https://gitlab.inria.fr/core-math/core-math/-/tree/6d3ab8f935f2c4724b93ea812583b12889b1dbb6).
Neither applies cleanly at
[a7efb970](https://gitlab.inria.fr/core-math/core-math/-/tree/a7efb970ffc10507f3b73b8a5352b19510ec8181).
No reapplication is needed.

The original workbench contributions in [compound.patch](compound.patch),
[nonfinite.patch](nonfinite.patch) and the [70 input pairs](../compoundf-directed/additional.wc)
are available under the [MIT license](../../LICENSE), copyright (c) 2026 eth100tx.
You may use, modify and redistribute them under those terms. Retain the
copyright and permission notices with copies or substantial portions.
The four original C files carry their own MIT notices. Preserve them.
Each patch contains the workbench license in its preamble, which Git skips
when applying. See [how to retain notices and replay](../../docs/PATCHES.md).

| Candidate | Upstream source at the tested base | Evidence and later changes |
|---|---|---|
| Binary32 compoundf | [compoundf.c](https://gitlab.inria.fr/core-math/core-math/-/blob/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/src/binary32/compound/compoundf.c), Alexei Sibidanov and Paul Zimmermann | [114-pair replay](../compoundf-directed/README.md). [7719a057](https://gitlab.inria.fr/core-math/core-math/-/commit/7719a05715633470c425fde58c6389e191eacd63) added all 70 rows. Upstream implemented its own changes. |
| Binary16 nonfinite | [expf16, logf16 and sinf16](https://gitlab.inria.fr/core-math/core-math/-/tree/6d3ab8f935f2c4724b93ea812583b12889b1dbb6/src/binary16), Maxence Ponsardin and Paul Zimmermann | [Four-mode comparison](../binary16-nonfinite/README.md). [a9715c2d](https://gitlab.inria.fr/core-math/core-math/-/commit/a9715c2dc65e32c7ecfdacdaea6701c2041cb576) added an expf16 NaN guard. Evaluate other paths and errno policy separately. |

On December 15, the original and packaged diffs passed `git apply --check`
and produced byte-identical C files in disposable copies of the hash-verified
base files. Both variants failed the check on the newer source files.
The [checksums](SHA256SUMS.json) cover these packaged copies. Each embedded
diff digest matches its original artifact. The numerical results above
belong to the December 14 tests. Current behavior still needs a fresh replay.
