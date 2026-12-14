"""Verify the table, no wrap and a counterexample to the one-unit comment."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, re, sys
from tan_words import lattice, residue_count


def atan_bounds(k):
    # Even number of terms gives the lower partial sum.
    lo = sum(F((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(300))
    return lo, lo + F(1, 601*k**601)


if not __debug__:
    raise SystemExit('Assertions required')
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'cde1808297906f0fcb5845c2a12bcfef3f7356bc1267da32589e9586190d39cf'
table = raw.split(b'T[20] = {')[1].split(b'}')[0]
T = [int(s, 16) for s in re.findall(rb'0x[0-9a-fA-F]+', table)]
assert len(T) == 20
a, b = atan_bounds(5)
c, d = atan_bounds(239)
low = 1/(32*b-8*c)
high = 1/(32*a-8*d)
assert int(low*2**1280) == int(high*2**1280) == sum(
    v << (64*(19-i)) for i, v in enumerate(T))
for E in range(1025, 2047):
    lo = 0x1921fb54442d18 if E == 1025 else 1 << 52
    i = max(0, (E-1075)//64)
    n = 3 if E < 1075 else 4
    A = sum(T[i+j] << (64*(n-1-j)) for j in range(n))
    f = (1075 if n == 3 else 1139+64*i)-E
    M, H = 1 << (192+f), 1 << (128+f)
    # Exclude the upper endpoint too. A zero residue would also be caught.
    assert not lattice(lo, 1 << 53, (-A) % M, M, H)
    assert residue_count(lo, 1 << 53, (-A) % M, M, H) == 0

A = (T[0] << 128) + (T[1] << 64) + T[2]
for m in range(1 << 52, (1 << 52)+100000):
    # E=1074, f=1. Keep the integer part here to avoid modular ambiguity.
    z = m*A >> 65
    if (m*A) % (1 << 65) + (m*T[3] >> 64) > 1 << 65:
        x = F(m, 2)
        lower = x*low*(1 << 128)-z
        upper = x*high*(1 << 128)-z
        assert 1 < lower < upper < 1+F(1,4096)
        print(json.dumps(dict(x=float(x).hex(), m=hex(m), words=hex(z % (1 << 128)),
             error_floor_at_scale_1e12=int(lower*10**12),
             error_ceiling_at_scale_1e12=int(upper*10**12)+1,
             top_wrap_candidates=0)))
        break
else:
    raise AssertionError('No counterexample in the declared window')
