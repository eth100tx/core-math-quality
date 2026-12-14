"""Exact caller-word counts for the pinned binary64 tan.c. Run without -O."""
import hashlib, json, re, sys
from pathlib import Path


def floor_sum(n, modulus, a, b):
    """Sum floor((a*j+b)/modulus), 0 <= j < n, nonnegative arguments."""
    result = 0
    while True:
        k, a = divmod(a, modulus)
        t, b = divmod(b, modulus)
        result += k*n*(n-1)//2 + t*n
        n, b = divmod(a*n+b, modulus)
        if not n:
            return result
        modulus, a = a, modulus


def residue_count(lo, hi, a, modulus, threshold):
    n = hi-lo
    return n + floor_sum(n, modulus, a, lo*a) - floor_sum(
        n, modulus, a, lo*a+modulus-threshold)


def lattice(lo, hi, a, modulus, threshold):
    """Independent count via two-dimensional exact lattice enumeration."""
    scale = threshold >> 53
    assert scale << 53 == threshold
    u, v = (scale, a), (0, modulus)
    def norm(x):
        return x[0]**2+x[1]**2
    while True:
        if norm(u) > norm(v):
            u, v = v, u
        q = (2*(u[0]*v[0]+u[1]*v[1])+norm(u))//(2*norm(u))
        if not q:
            break
        v = v[0]-q*u[0], v[1]-q*u[1]
    det = abs(u[0]*v[1]-u[1]*v[0])
    assert det == scale*modulus
    def indices(w):
        bound = threshold*(abs(w[0])+abs(w[1]))//det
        assert bound <= 1000
        return range(-bound, bound+1)
    hits = []
    for i in indices(v):
        for j in indices(u):
            x, y = i*u[0]+j*v[0], i*u[1]+j*v[1]
            if scale*lo <= x < scale*hi and 0 <= y < threshold:
                assert x % scale == 0 and (x//scale)*a % modulus == y
                hits.append(x//scale)
    return hits


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    raw = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'cde1808297906f0fcb5845c2a12bcfef3f7356bc1267da32589e9586190d39cf'
    table = raw.split(b'T[20] = {')[1].split(b'}')[0]
    T = [int(s, 16) for s in re.findall(rb'0x[0-9a-fA-F]+', table)]
    assert len(T) == 20
    for a in range(65):
        for t in (1, 2, 4, 16, 64):
            assert residue_count(3, 37, a, 64, t) == sum(
                a*m % 64 < t for m in range(3, 37))
    hits = []
    total = 0
    for E in range(1025, 2047):
        lo = 0x1921fb54442d18 if E == 1025 else 1 << 52
        hi = 1 << 53
        total += hi-lo
        if E < 1075:
            limbs, f = T[:3], 1075-E
        else:
            i = (E-1075)//64
            limbs, f = T[i:i+4], 1139+64*i-E
        A = 0
        for limb in limbs:
            A = (A << 64) + limb
        M, H = 1 << (192+f), 1 << (128+f)
        values = lattice(lo, hi, A, M, H)
        assert len(values) == residue_count(lo, hi, A, M, H)
        for m in values:
            hits.append([E, hex(m), hex((m*A % M) >> (64+f))])
    print(json.dumps(dict(exponents=1022, magnitudes=total, c1_zero=hits)))
