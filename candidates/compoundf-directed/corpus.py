"""Check the exact ordered pairs in the pinned compoundf.wc."""
import sys
from fractions import Fraction
from pathlib import Path
def number(s):
    s=s.strip().lower()
    if s.strip('+-') in {'nan','snan','inf'}:
        return None
    if '0x' not in s:
        return Fraction(s)
    sign = -1 if s.startswith('-') else 1
    mant,exp=s.strip('+-')[2:].split('p')
    a,_,b=mant.partition('.')
    return sign*int(a+b,16)*Fraction(2)**(int(exp)-4*len(b))
pairs={(n,p) for n in range(84,128) for p in (1,-2,-3)
       if n*p%2==0 and n*p>=-294}
assert len(pairs)==74
seen=set()
for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines():
    row=line.split('#')[0].strip()
    if not row:continue
    a,b=row.split(',')
    x=number(a)
    if x is None or x < 2**84:continue
    y=number(b)
    if y is not None:seen.add((x,y))
found={(n,p) for n,p in pairs if (2**n,Fraction(p,2)) in seen}
assert found=={(90,1),(126,1),(108,-2),(90,-3)},found
for n,p in sorted(pairs-found):
    print(f"0x1p+{n},{float(Fraction(p,2)).hex()}")
