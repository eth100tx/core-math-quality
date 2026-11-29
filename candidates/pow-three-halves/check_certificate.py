#!/usr/bin/env python3
"""Check finite pow(x,3/2) certificates, without the generator or MPFR."""
from fractions import Fraction
import json
from pathlib import Path
import sys

def dyadic(bits):
    b=int(bits,16) if isinstance(bits,str) else bits
    assert 0<b<0x7ff0000000000000 and not b>>63
    e=(b>>52)&2047; m=(b&((1<<52)-1))+(1<<52 if e else 0)
    e=(e-1023-52) if e else -1074
    return Fraction(m<<max(e,0),1<<max(-e,0))

def verify(row):
    x=dyadic(row['x']); assert Fraction(1,1<<100)<=x<=1<<100
    n=x*x*x;lo=int(row['lo'],16);hi=int(row['hi'],16)
    a=dyadic(lo);b=dyadic(hi)
    assert hi==lo+1 and a*a<=n<b*b
    if a*a==n: result=[lo]*4;kind='exact'
    else:
        midpoint=(a+b)/2
        if n<midpoint*midpoint: rn=lo;kind='below'
        elif n>midpoint*midpoint:rn=hi;kind='above'
        else:rn=lo if lo%2==0 else hi;kind='tie-even-down' if rn==lo else 'tie-even-up'
        result=[rn,lo,hi,lo]
    assert row['kind']==kind
    assert row['expected']==[f'{b:016x}' for b in result]
    return kind

def main():
    data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'));counts={}
    for row in data['rows']:
        k=verify(row);counts[k]=counts.get(k,0)+1
    assert len({r['x'] for r in data['rows']})==len(data['rows'])
    assert counts.get('tie-even-down',0)>0 and counts.get('tie-even-up',0)>0
    # Wrong neighbor must be rejected independently of the generator.
    bad=dict(data['rows'][0]);bad['lo']=f"{int(bad['lo'],16)+1:016x}"
    bad['hi']=f"{int(bad['hi'],16)+1:016x}";rejected=False
    assert int(bad['hi'],16)==int(bad['lo'],16)+1
    try:verify(bad)
    except AssertionError:rejected=True
    assert rejected
    for kind in ('tie-even-down','tie-even-up'):
        bad=next(dict(row) for row in data['rows'] if row['kind']==kind)
        bad['expected']=list(bad['expected'])
        bad['expected'][0]=bad['hi'] if kind=='tie-even-down' else bad['lo']
        rejected=False
        try:verify(bad)
        except AssertionError:rejected=True
        assert rejected
    print(json.dumps({'rows':len(data['rows']),'counts':counts,'wrong_neighbor_rejected':True,
                      'wrong_neighbor_control':'adjacent bounds shifted together; squared inequality rejects',
                      'both_wrong_tie_parities_rejected':True}))

if __name__=='__main__':main()
