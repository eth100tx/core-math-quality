# Exact pow(x, 3/2) reference slice

This package certifies **644 sampled positive binary64 x values in [2^-100, 2^100]**, with the exponent fixed at exactly 1.5. An independent bit-decoding checker validates squared dyadic inequalities for all four rounding modes. Direct 53-bit MPFR pow agrees with both the certificates and sqrt of the exact cube. [Receipt](../../weekly/2026-11-29/pow-reference.json)

For a <= sqrt(x^3) < b, consecutive binary64 neighbors a,b are certified by a^2 <= x^3 < b^2. Exact comparison to ((a+b)/2)^2 selects nearest, with even-significand tie handling. Directed rounding uses a or b. Positive normal inputs and outputs avoid overflow/subnormal encoding issues in this deliberately restricted slice.

The sample includes 107 exact values, 531 non-ties and six exact midpoint ties (three of each parity). For x=220001^2 and x=220003^2, sqrt(x^3) equals 220001^3 or 220003^3, respectively: odd 54-bit integers giving opposite nearest-even decisions. Scaling x by 2^40 or 2^-40 preserves these ties. An adjacent pair with both bounds shifted upward is rejected by the squared inequality, and deliberately wrong nearest-even choices of both parities are rejected. This is finite certificate checking, not an exhaustive domain census or a bivariate coverage claim.

Check the committed certificates using only Python's standard library:

```sh
python3 -I -B candidates/pow-three-halves/check_certificate.py candidates/pow-three-halves/certificates.json
```

Regenerate the bounded sample and cross-check with MPFR on Linux x86-64, under the normal one-runner lock and monitored cap (Python 3.10+, GCC, MPFR/GMP development libraries):

```sh
timeout 300 python3 -I -B candidates/pow-three-halves/generate.py .work/your-unique-pow-reference
```

Do not disable Python assertions. The receipt records compiler flags and output/certificate digests. MPFR 4.2.1 and GMP 6.3.0 were used for this run. At most 159 significant bits occur in the exact cube, so the 160-bit cube operation must return exact; final pow and sqrt each round directly to 53 bits, avoiding double rounding. The certificate checker decodes dyadics independently and does not import the generator or MPFR, although it checks the same mathematical criterion.

No CORE-MATH implementation is linked or executed. Hardware flags and errno were not tested; no new bug, native qualification, corpus novelty or publication novelty is claimed. The full current pow corpus download did not complete in the bounded acquisition attempt. Next qualify a restricted native adapter against these certificates, with separate values/flags/errno channels and negative controls. Keep angular stage comparison and the missing hypot completeness census separate; do not resume the old mixed exponent-perturbation sweep unchanged.
