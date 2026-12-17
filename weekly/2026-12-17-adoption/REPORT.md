# December 17 · atan2 adopted and hypot repaired separately

At [2c5c3189](https://gitlab.inria.fr/core-math/core-math/-/tree/2c5c3189da16e4942e4ccbb6dd35abc46a6abc8a), **neither December 16 patch needs applying**. The atan2 change landed as tested. The upstream hypot repair uses a different snapshot location and passed the focused checks below.

## Binary64 atan2

[4c19ce65](https://gitlab.inria.fr/core-math/core-math/-/commit/4c19ce65812d6981a9039851cab78692caec5eed) produced the exact tested implementation. Applying the [licensed patch](https://github.com/eth100tx/core-math-quality/blob/e07706b5865965bd791fd9e7bb370617d56d41a8/candidates/2026-12-16-fenv/atan2.patch) to its base 97a2730c gives the same atan2.c bytes as both 4c19ce65 and 2c5c3189. The later 80dfd745 changes a test count. The [earlier timings](../2026-12-16-fenv/REPORT.md) remain specific to their input distributions and builds. No new timing run.

## Binary64 hypot

[1f0aa4c4](https://gitlab.inria.fr/core-math/core-math/-/commit/1f0aa4c472cacf2460e4d4f40f5a5e6cb7fa0ba8) saves flags at function entry when CORE_MATH_CHECK_INEXACT is defined and retains the late saves otherwise. The workbench proposal saved just before the squares in the affected path. The new upstream file is unchanged at 2c5c3189.

On Linux x86-64-v3 under WSL with CORE_MATH_CHECK_INEXACT, GCC 13.3 and Clang 18.1.3 returned exactly 5 for (3,4) with no flags raised from clear and errno zero in all four rounding modes. The GCC MPFR driver passed 265,648 checks per mode on the pinned hypot.wc, including the previous failure. [Output](result.log) · [Source and patch hashes](evidence.json)

This replay checks the optional configuration only. It does not exercise preset flags or establish correctness for every input. No new default-build or timing claim.

## Replay

Use the clean 2c5c3189 tree as SRC and an empty writable directory outside it as OUT. Check the source hashes against evidence.json. From this directory, with both compilers, MPFR and GMP development headers, and the previous [witness](../2026-12-16-fenv/witness.c) available, run the following under local runner limits.

```sh
mkdir -p "$HOME/.local/state"
bash replay.sh "$SRC" "$OUT"
```

For the adoption comparison, apply the packaged atan2 diff in a separate clean 97a2730c checkout using [the patch procedure](../../docs/PATCHES.md). Compare the SHA-256 of src/binary64/atan2/atan2.c against the recorded applied hash. Keep the historical patch and its license together.
