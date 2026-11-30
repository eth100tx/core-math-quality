#!/usr/bin/env python3
"""Offline exact certificate and receipt checks. Does not execute CORE-MATH."""
from pathlib import Path
from fractions import Fraction as F
import csv,json,struct
ROOT=Path(__file__).resolve().parent
for patch in ['const.patch','pow-sign-table.patch']:
    assert b'\r' not in (ROOT/patch).read_bytes(), 'Patch must preserve upstream LF context'
def hx(s):
    m,e=s.lower().split('p');m=m[2:];a,_,b=m.partition('.')
    return F(int(a+b,16))*F(2)**(int(e)-4*len(b))
def bounds(q,terms):
    assert 0<q<1
    s=sum(((-1)**i*q**(2*i+1)/F(2*i+1) for i in range(terms)),F(0))
    t=s+(-1)**terms*q**(2*terms+1)/F(2*terms+1)
    return min(s,t),max(s,t)
def prefix(z,n):
    e=z.numerator.bit_length()-z.denominator.bit_length()+1
    while z<F(2)**(e-1):e-=1
    while z>=F(2)**e:e+=1
    t=z*F(2)**(n-e)
    return e,format(t.numerator//t.denominator,'0'+str(n)+'b')
def check(p,y,x,terms,bit,run,round_bit=None,exponent=None):
    for v in [y,x]:
        assert v.denominator & (v.denominator-1)==0
        n=v.numerator
        while n%2==0:n//=2
        assert n.bit_length()<=p
    lo,hi=bounds(y/x,terms);e,a=prefix(lo,6*p+64);f,b=prefix(hi,6*p+64)
    n=0
    while p+1+n<len(a) and a[p+1+n]==a[p+1]:n+=1
    assert e==f and p+1+n<len(a) and a[:p+n+2]==b[:p+n+2]
    assert a[p+1]==bit and n==int(run)
    if round_bit is not None:assert a[p]==round_bit
    if exponent is not None:assert e==int(exponent)
cert=json.loads((ROOT/'ATAN-EXACT.json').read_text())
assert len(cert['added_rows'])==400 and len(cert['elementary_tiny_ones_examples'])==5 and len(cert['restricted_census_ones'])==9
for d in cert['added_rows']:
    check(int(d['p']),hx(d['y']),hx(d['x']),5,d['bit'],d['run'],d['round_bit'],d['exponent'])
for d in cert['elementary_tiny_ones_examples']:
    check(d['p'],hx(d['y']),hx(d['x']),5,d['bit'],d['run'],d['round_bit'])
for d in cert['restricted_census_ones']:
    check(int(d['p']),hx(d['y']),hx(d['x']),d['exact_series_terms'],d['bit'],d['run'],d['round_bit'])
def dbl(s):return struct.unpack('>d',bytes.fromhex(s))[0]
transforms=json.loads((ROOT/'pow-transform-certificates.json').read_text())
assert len(transforms)==20
for d in transforms:
    x=F(dbl(d['x_bits']));y=F(dbl(d['y_bits']))
    assert x==F(2)**d['k'] and d['k']*y==int(d['product_integer'])>1024
    sx=F(dbl(d['source_x']));sy=F(dbl(d['source_y']))
    sk=sx.numerator.bit_length()-sx.denominator.bit_length()
    assert sx==F(2)**sk and sk*sy==d['k']*y
ref={(d['x_bits'],d['y_bits'],d['mode']):d['reference_bits'] for d in csv.DictReader((ROOT/'target-reference.csv').open())}
data=[]
for name in ['pow','derived']:
    data+=list(csv.DictReader((ROOT/f'{name}-observations.csv').open()))
key=lambda d:(d['x_bits'],d['y_bits'],d['mode'])
assert len(data)==22904 and len({key(d) for d in data})==22904
assert all(d['oracle']=='certified' and d['expected_bits']==ref[key(d)] for d in data)
bad=lambda d:d['result_bits']!=ref[key(d)]
assert sum(map(bad,data))==295
latest=[]
for name in ['pow','derived']:
    latest+=list(csv.DictReader((ROOT/f'latest-{name}-observations.csv').open()))
assert len(latest)==len(data) and all(d['expected_bits']==ref[key(d)] for d in latest)
assert sum(map(bad,latest))==212
latest_by_key={key(d):d for d in latest}
resolved=[d for d in data if bad(d) and not bad(latest_by_key[key(d)])]
assert len(resolved)==83 and all(d['kind']=='supplied' and d['mode']=='RN' for d in resolved)
controls=[d for d in data if d['kind']=='control'];assert len(controls)==24 and not any(map(bad,controls))
# Exercise the comparison path with wrong-value and wrong-rounding-mode controls.
mutated=dict(controls[0]);mutated['result_bits']=f"{int(mutated['result_bits'],16)^1:016x}";assert bad(mutated)
ru=next(d for d in controls if d['mode']=='RU' and d['expected_bits']=='0000000000000001')
rn=next(d for d in controls if d['mode']=='RN' and d['x_bits']==ru['x_bits'] and d['y_bits']==ru['y_bits'])
mutated=dict(ru);mutated['result_bits']=rn['result_bits'];assert bad(mutated)
obj=json.loads((ROOT/'const-object-checks.json').read_text());assert len(obj)==44 and sum(d['before_sha256']==d['after_sha256'] for d in obj)==43
print('PASS: 400 added atan2 rows, five tiny examples, nine restricted one-run hits, 20 exact pow transforms, 22,904 four-mode observations and independent-rounding agreement; wrong-value/wrong-mode controls rejected. This is not a full-format census or corpus-membership check.')
