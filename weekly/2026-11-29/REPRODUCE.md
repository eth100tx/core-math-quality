# Reproduce the November 29 scoped review

Implementation `b464d7d0280f4c5091b8d2fff80b6cb03ab1d37f`; proof `caab04f50e5f248f3777b0e8ef79a02b0302ccd1`; workbench start `9a0266a92a38e38d6d50bb4deb3927d1b7f5d984`.

Follow the commands and exact source guard in the [tangent harness](../../candidates/tan-set-dd-regression/README.md) and the [pow reference package](../../candidates/pow-three-halves/README.md). Use a qualified Linux x86-64 environment, the existing single-runner lock, a monitored outer cap and unique disposable work directories. No protected source is changed. Each child has its own timeout, at most one minute; the outer numerical dispatch is capped at five minutes. Setup/download is separate and must also remain bounded.

The standard GCC Linux doctor passed with GCC 13.3, MPFR 4.2.1 and GMP 6.3.0. Tangent additionally used Clang 18.1.3. Four rounding modes were selected successfully in each helper execution. All recorded configurations use baseline x86-64 and `-frounding-math`; both builds use contraction off and helper builds additionally use UBSan. No current Windows or ARM execution is claimed.

All stored SHA-256 manifests bind the published sources and receipts. The pow certificate digest is additionally bound in its receipt. The tangent receipt binds full upstream source, extracted helper and all four output streams. Public reproduction must not use Python `-O`, which disables assertions. Hardware exception and errno observations are reported only for the extracted helper. Pow references do not test either channel.
