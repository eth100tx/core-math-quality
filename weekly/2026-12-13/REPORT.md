# December 13 · A tangent bound and the pow overflow repair

The revised binary64 pow passed the focused replay, including the 53 previously failing overflow inputs. In tangent, one intermediate error estimate in a source comment is too small. The corrected estimate still fits the stated fast-reduction budget. No wrong tangent result follows from this finding.

## Tangent · the one-unit bound before set_dd is too small

For `x = 0x1.0000000001defp+51` the two words **before** `set_dd` represent `0xf7ae9ea9c8a29ae217376f7e8861b483 / 2^128`. Subtracting this from the true fractional part of x/(2π) gives between **1.000053249100 and 1.000053249101** units of 2^-128. The comment immediately before the call claims less than one. The earlier tail estimate omits the input significand multiplier m. [Proposed comment patch](tan-comments.patch) · [exact witness checker](tan_tail.py). The patch applied cleanly on a disposable copy. We checked that only comments change. It has not been submitted upstream.

For the pinned `src/binary64/tan/tan.c`, let E denote the biased exponent and m the 53-bit integer significand of the magnitude. The only call to `set_dd` is in the large branch of `reduce_fast`. Its domain starts immediately above `0x1.921fb54442d17p+2`. For E=1025 the first m is 0x1921fb54442d18. For E=1026 through 2046 m starts at 2^52. In every case m < 2^53. For a base B=2^64 concatenate the indicated table words, most significant first, into A.

| E | A | final shift f |
|---|---|---|
| 1025–1074 | T[0] through T[2] | 1075−E |
| 1075–2046 | T[i] through T[i+3], i=floor((E−1075)/64) | 1139+64i−E |

Here x=m·2^(E−1075) and words before T[i] contribute only integers. The multiply and carry chain computes floor(mA/B) modulo B³. Each carry adds the high word plus the carry from the previous low-word sum. The last high product may wrap modulo B³, which discards an integer after scaling since f≤64. The final two words form N=floor(mA/2^(64+f)) mod 2^128, including f=64 where the C code selects whole words.

**The caller excludes both (0,1) and (0,0x8000000000000001).** With M=2^(192+f) and H=2^(128+f), the high word vanishes iff mA mod M is below H. For each of the 1,022 exponents [the checker](tan_words.py) sums the indicator 1+floor(mA/M)−floor((mA+M−H)/M) by Euclidean reduction. A second exact calculation enumerates lattice points (s·m, mA−kM) with s=H/2^53 in the rectangle [s·lo,H) × [0,H). Integer swaps and shears preserve the lattice. Inverting the reduced two-vector basis bounds each coefficient by H times the other vector's 1-norm divided by the absolute determinant. Both counts are zero in every interval. This covers 4,600,108,181,047,988,968 magnitudes. It excludes the whole zero-high-word branch, including the shift-by-64 guard for (0,1). Keep the [standalone helper tests](../../candidates/tan-set-dd-regression/README.md) for future caller changes.

Repeating both counts for −A excludes residues strictly above M−H, hence N/2^128 ≤ 1−2^-64. The table checker encloses 1/(2π) via the alternating arctangent series and Machin's identity, confirming all 20 words. The omitted table tail contributes less than m/B in pre-shift low units. The dropped low product contributes less than one. The combined error after shifting is therefore below (2^f−1+1+2^-11)/2^f ≤ 1+2^-12 low units. This cannot wrap across 1. Adding the helper truncation below 2^-106 (53 leading bits followed by up to 53 residual significant bits, with 64 residual positions available after normalization) gives less than 2^-105.999. These are exact finite checks and a source-level argument for this reduction step. They do not establish correct rounding of tan.

## Pow · all prior overflow failures clear in the replay

Each of GCC 13.3 and Clang 18.1.3 at baseline x86-64 and v3 produced identical CSV bytes. Each build matched **25,480/25,480** values in RN, RZ, RU and RD. The [November 30](../2026-11-30-followup/REPORT.md) sample consists of 116 supplied cases, 5,568 neighbors, six controls and 36 transformations. Previously 33 supplied and 20 transformed cases failed in all four modes. The other 16 transformed cases already passed. The revised code passed all of these, including the 83 supplied underflow cases that already passed in the November 30 follow-up. This tests the combined upstream changes without attributing the result to one commit.

The remaining 644 inputs are the [fixed 3/2 certificates](../../candidates/pow-three-halves/README.md). All 107 exact cases, 531 non-ties and six midpoint ties matched in every mode. On the certificate slice, flipping one output bit rejected all 2,576 comparisons per build. Forcing nearest rejected 509 RZ, 28 RU and 509 RD comparisons. RZ and RD coincide for positive results. The [receipt](pow.json) separates flags and errno. On the certificate slice each build recorded 428 clear masks, 2,148 inexact masks and zero errno throughout. We checked values against directed MPFR bounds and the earlier direct binary64 references or exact certificates. Flag and errno observations have no standards verdict. This is a restricted sample, without full pow corpus or general compiler qualification.

## Scope and next pickups

[Inventory](INVENTORY.json) covers 135 implementation and 29 proof paths since the separate full-review bases. Implementation `e47f6991d5504025b5f533109c4bf0d82a02e905`, proofs `741cbd48ca4377d47fc7d5a8efbdd10950d91225`. The [December 1 adoption](../2026-12-01-adoption/README.md) remains reflected in the source. The 11 scalar files are unchanged from that revision, the pow sign array is still static const, and the intervening pow.wc diff removes no lines. Recent updates include signed overflow handling and exception bookkeeping in pow, shift-based table indexing in sin/cos/sincos/tan, and exception-check switches in shared tests. We did not rerun sine, validate the entire proof tree or refresh routine coverage. The recent exp proof diff was collapsed and exp remains paused. Hypot census regeneration still lacks its original dependencies. Prior full-review watermarks remain in place.

1. Review the [tangent comment patch](tan-comments.patch) and exact bound. Recheck the table and caller if either changes.
2. Use the [pow replay](REPRODUCE.md) to isolate underflow flag preservation with preset flags near the normal boundary in the next bivariate slot.
3. Check the [shared test switches](INVENTORY.json) against the intended exception checks with minimal injected controls before relying on disabled-check profiles.

[Reproduction](REPRODUCE.md) · [Review](REVIEW.md) · [Learning](LEARNING.md) · [Roadmap](../../ROADMAP.md)
