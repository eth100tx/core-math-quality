#!/usr/bin/env python3
"""Bounded exact reference slice: positive normal x, exponent fixed at 3/2."""
from fractions import Fraction
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess

def value(bits):
    return Fraction.from_float(struct.unpack('>d',bits.to_bytes(8,'big'))[0])

def bits(x): return int.from_bytes(struct.pack('>d',x),'big')

def sample():
    low=bits(float.fromhex('0x1p-100')); high=bits(float.fromhex('0x1p100'))
    out=set()
    for k in range(-100,101):
        b=(k+1023)<<52
        out.update(v for v in (b-1,b,b+1) if low<=v<=high)
    for k in (-100,-50,-1,0,1,50,99):
        for m in (1,2,0x5555555555555,0xaaaaaaaaaaaaa,(1<<52)-2,(1<<52)-1):
            out.add(((k+1023)<<52)|m)
    # Exact, midpoint of both parities, then a larger inexact odd cube.
    for n in (1,2,3,208063,220001,220003,262145):
        base=bits(float(n*n))
        for shift in (-40,0,40):
            b=base+(shift<<52)
            if low<=b<=high:out.add(b)
    return sorted(out)

def certificate(x):
    target=value(x)**3;lo=0;hi=0x7fefffffffffffff
    while lo<hi:
        mid=(lo+hi+1)//2
        if value(mid)**2<=target:lo=mid
        else:hi=mid-1
    upper=lo+1;a=value(lo);b=value(upper)
    assert a*a<=target<b*b
    if a*a==target:result=[lo]*4;kind='exact'
    else:
        delta=target-((a+b)/2)**2
        if delta<0:rn=lo;kind='below'
        elif delta>0:rn=upper;kind='above'
        else:rn=lo if lo%2==0 else upper;kind='tie-even-down' if rn==lo else 'tie-even-up'
        result=[rn,lo,upper,lo]
    return {'x':f'{x:016x}','lo':f'{lo:016x}','hi':f'{upper:016x}',
            'kind':kind,'expected':[f'{b:016x}' for b in result]}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);args=ap.parse_args()
    args.work.mkdir(parents=True,exist_ok=True);root=Path(__file__).resolve().parent
    rows=[certificate(x) for x in sample()]
    data={'domain':'binary64 positive normal sample in [2^-100,2^100], exponent exactly 1.5',
          'mode_order':['RN','RD','RU','RZ'],'rows':rows}
    cert=args.work/'certificates.json';cert.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    check=subprocess.run(['python3','-I','-B',str(root/'check_certificate.py'),str(cert)],check=True,text=True,capture_output=True,timeout=60)
    exe=args.work/'mpfr-reference'
    flags=['-std=c11','-O2','-march=x86-64','-frounding-math','-ffp-contract=off']
    subprocess.run(['gcc',*flags,str(root/'reference.c'),'-lmpfr','-lgmp','-o',str(exe)],check=True,capture_output=True,timeout=60)
    p=subprocess.run([str(exe)],input='\n'.join(r['x'] for r in rows)+'\n',text=True,capture_output=True,check=True,timeout=60)
    lines=p.stdout.splitlines();assert len(lines)==4*len(rows)
    for i,row in enumerate(rows):
        for j,line in enumerate(lines[4*i:4*i+4]):
            m,pb,sb,pt,st=line.split();assert int(m)==j and pb==sb==row['expected'][j]
            assert pt==st and ((pt=='0')==(row['kind']=='exact'))
    receipt={'scope':data['domain'],'sample_count':len(rows),'mode_observations':len(lines),
             'certificate_check':json.loads(check.stdout),'mpfr_agreement':'direct 53-bit pow and sqrt of exact 160-bit cube',
             'compiler':subprocess.check_output(['gcc','--version'],text=True,timeout=60).splitlines()[0],'flags':flags,
             'certificates_sha256':hashlib.sha256(cert.read_bytes()).hexdigest(),
             'reference_stdout_sha256':hashlib.sha256(p.stdout.encode()).hexdigest(),
             'core_math_executed':False,'hardware_flags':'not tested','errno':'not tested',
             'limits':'No general pow qualification, corpus novelty, completeness or bivariate coverage claim.'}
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
