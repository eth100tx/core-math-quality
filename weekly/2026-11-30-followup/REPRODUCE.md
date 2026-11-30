# Reproduce this scoped follow-up

Use Linux x86-64 with GCC 13.3 or Clang 18.1.3, MPFR 4.2.1 and GMP 6.3.0. Run the workbench `doctor` for the chosen profile before numerical checks. Obtain source files at the implementation pin in EVIDENCE.json and verify every used source SHA-256. Do not modify a protected source checkout: copy sources to a fresh ignored `.work/` directory. Use the operator's single-runner lock and finite outer budget.

The offline exact checks need only Python:

```sh
timeout 600 python3 verify.py
```

From a disposable directory containing these artifacts and a verified `src/` tree:

```sh
gcc -O2 -frounding-math -march=x86-64 atan_prefix.c -lmpfr -lgmp -o atan_prefix
timeout 600 ./atan_prefix < atan-added-input.txt > atan-prefix.csv
gcc -O2 -frounding-math -march=x86-64 atan_small.c -lmpfr -lgmp -o atan_small
timeout 600 ./atan_small 11 > atan-small-11.csv
gcc -O2 -frounding-math -fno-fast-math -march=x86-64 -DCORE_MATH_SUPPORT_ERRNO pow_probe.c src/binary64/pow/pow.c -lmpfr -lgmp -lm -o pow_probe
timeout 600 ./pow_probe < pow-input.txt > pow-observations.csv
timeout 600 ./pow_probe < pow-derived-input.txt > derived-observations.csv
gcc -O2 -frounding-math -march=x86-64 pow_target_reference.c -lmpfr -lgmp -o target_reference
timeout 600 ./target_reference < pow-input.txt > reference.csv
```

`pow_probe` deliberately exits 1 when a value mismatch or unresolved oracle is present; retain its output and do not interpret that exit as a harness crash or silently convert it to PASS. Inputs are exact binary64 bit encodings; flags and errno are captured immediately after the uninstrumented call. The interval oracle rounds both endpoints; finite positive extreme results are bounded separately. The second oracle uses direct 53-bit MPFR, emin=-1073/emax=1024 and `mpfr_subnormalize` with the returned ternary value.

Repeat native comparisons with Clang and `-march=x86-64-v3` only after qualification. For static-const comparisons, apply `const.patch` to a separate copy, compile each affected file before/after using those four O2 configurations, and compare object bytes. The documented GCC baseline cosh difference must not be reported as byte identity. No full numerical campaign was run for that candidate.

The independent minimal witness uses no MPFR:

```sh
gcc -O2 -frounding-math -ffp-contract=off -march=x86-64 -DCORE_MATH_SUPPORT_ERRNO pow_minimal.c src/binary64/pow/pow.c -lm -o minimal
timeout 30 ./minimal 0x1p-674 -0x1.1127428849747p+1015
```

It was also tested with GCC/Clang at O0/O2. A separate Clang O1 build with `-fsanitize=float-cast-overflow -fno-sanitize-recover=all` diagnoses the infinity-to-int64_t conversion. Sanitizer evidence is separate from the uninstrumented value result.

The atan2 small search is complete only for its explicit normalized positive window and p=8,9,10,11. Its progress counters and known final input counts must complete; a timeout is partial. The rational verifier checks each reported one-run hit independently using alternating-series bounds, not the search's MPFR output. Whole-corpus membership and full-format completeness remain unknown.

For the sign-array candidate, apply `pow-sign-table.patch` to a separate copy of the **latest_pow_pin** source. Compile the original pow.c with `-Dcr_pow=cr_pow_before` and the patched copy with `-Dcr_pow=cr_pow_after`, both using the flags above; link both objects with `pow_sign_regression.c` and libm. Run the resulting program with `timeout 60`. Expected: `observations=816 before_after_differences=0` for each GCC/Clang baseline/v3 configuration. These compare 12 negative bases, 17 integer exponents, four modes, result bits, flags and errno; they do not claim absolute correctness of either implementation on all those values.
