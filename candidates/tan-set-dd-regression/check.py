#!/usr/bin/env python3
"""Finite internal-helper regressions; not public tan input witnesses."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import struct
import subprocess

SOURCE_SHA256 = 'c70880173e79777b781672b880d50e7664dd4363f312aae7ecff79510158e763'
PIN = 'b464d7d0280f4c5091b8d2fff80b6cb03ab1d37f'
FLAGS = ['-std=c11', '-O2', '-march=x86-64', '-frounding-math', '-ffp-contract=off',
         '-fsanitize=undefined', '-fno-sanitize-recover=undefined']
MAIN = r'''
int main(void) {
  uint64_t a,b; unsigned count=0;
  int modes[4]={FE_TONEAREST,FE_DOWNWARD,FE_UPWARD,FE_TOWARDZERO};
  while(scanf("%" SCNx64 " %" SCNx64,&a,&b)==2) {
    if (++count>20000) return 9;
    for(int m=0;m<4;m++) {
      if(fesetround(modes[m])) return 10;
      feclearexcept(FE_ALL_EXCEPT); errno=123;
      b64u64_u h,l; set_dd(&h.f,&l.f,a,b);
      int flags=fetestexcept(FE_ALL_EXCEPT), err=errno;
      printf("%d %016" PRIx64 " %016" PRIx64 " %d %d\n",m,h.u,l.u,flags,err);
    }
  }
  return ferror(stdin)?11:0;
}
'''

def fixtures():
    mask=(1<<64)-1
    words={0,mask}
    for k in range(64):
        for delta in (-1,0,1):
            v=(1<<k)+delta
            if 0<=v<=mask: words.add(v)
    tails=[0,1,2,0x7ff,0x800,0x801,1<<63,(1<<63)+1,mask]
    pairs={(a,b) for a in words for b in tails}|{(0,b) for b in words}
    for i in range(128):
        for j in range(i+1):
            n=(1<<i)|(1<<j); pairs.add((n>>64,n&mask))
    return sorted(pairs)

def units(bits):
    f=Fraction.from_float(struct.unpack('>d',bits.to_bytes(8,'big'))[0])*(1<<128)
    assert f.denominator==1
    return f.numerator

def validate(pair,h,l):
    a,b=pair; n=(a<<64)|b
    hn,ln=units(h),units(l)
    shift=max(0,n.bit_length()-53)
    assert hn==((n>>shift)<<shift), ('high',pair)
    assert ln>=0 and (not hn or ln < (1<<shift)) and 0<=n-hn-ln<(1<<22), ('reconstruction',pair)
    if a==0: assert hn+ln==n, ('low-word exactness',pair)
    return n-hn-ln

def run(exe,pairs):
    data=''.join(f'{a:016x} {b:016x}\n' for a,b in pairs)
    return subprocess.run([str(exe)],input=data,text=True,capture_output=True,timeout=60)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('work',type=Path)
    args=ap.parse_args(); raw=args.source.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCE_SHA256: raise SystemExit('Source hash mismatch')
    args.work.mkdir(parents=True,exist_ok=True)
    src=raw.decode(); start=src.index('static void\nset_dd');end=src.index('\n/* Assuming',start)
    helper=src[start:end]
    license=src[:src.index('*/')+2]
    prefix=license+'\n#include <stdint.h>\n#include <inttypes.h>\n#include <stdio.h>\n#include <fenv.h>\n#include <errno.h>\ntypedef union { double f; uint64_t u; } b64u64_u;\n'
    pairs=fixtures(); results=[]
    for cc,opt in [('gcc','-O0'),('gcc','-O2'),('clang-18','-O0'),('clang-18','-O2')]:
        flags_build=[opt if flag=='-O2' else flag for flag in FLAGS]
        c=args.work/(cc+'.c');exe=args.work/(cc+'.exe');c.write_text(prefix+helper+MAIN)
        subprocess.run([cc,*flags_build,str(c),'-lm','-o',str(exe)],check=True,capture_output=True,timeout=60)
        p=run(exe,pairs);assert p.returncode==0,p.stderr
        rows=p.stdout.splitlines();assert len(rows)==4*len(pairs)
        errors=[];flags=set();errnos=set()
        for i,pair in enumerate(pairs):
            outputs=[]
            for mode,row in enumerate(rows[4*i:4*i+4]):
                m,h,l,f,e=row.split();assert int(m)==mode
                h,l=int(h,16),int(l,16);errors.append(validate(pair,h,l));outputs.append((h,l));flags.add(int(f));errnos.add(int(e))
            assert len(set(outputs))==1
        assert flags=={0} and errnos=={123}
        output_sha256=hashlib.sha256(p.stdout.encode()).hexdigest()
        # Construct each defect in isolation; these are not historical checkouts.
        badshift=helper.replace('(e == 63) ? 0 : c0 << (e+1)','c0 << (e+1)')
        assert badshift!=helper
        c.write_text(prefix+badshift+MAIN)
        subprocess.run([cc,*flags_build,str(c),'-lm','-o',str(exe)],check=True,capture_output=True,timeout=60)
        neg=run(exe,[(0,1)]);assert neg.returncode!=0 and 'shift exponent 64' in neg.stderr,neg.stderr
        badexp=helper.replace('((f - 53 - g) << 52) | (c0 >> 12)','((f - 52 - g) << 52) | (c0 >> 12)')
        assert badexp!=helper
        c.write_text(prefix+badexp+MAIN)
        subprocess.run([cc,*flags_build,str(c),'-lm','-o',str(exe)],check=True,capture_output=True,timeout=60)
        neg=run(exe,[(0,(1<<63)+1)]);assert neg.returncode==0
        row=neg.stdout.splitlines()[0].split(); rejected=False
        try:validate((0,(1<<63)+1),int(row[1],16),int(row[2],16))
        except AssertionError:rejected=True
        assert rejected
        results.append({'compiler':subprocess.check_output([cc,'--version'],text=True,timeout=60).splitlines()[0],
            'flags':flags_build,'pairs':len(pairs),'mode_observations':len(rows),'max_error_units_2neg128':max(errors),
            'stdout_sha256':output_sha256,
            'observed_exception_masks':sorted(flags),'observed_errno':sorted(errnos),'errno_initial':123,
            'shift_by_64_control':'UBSan rejected','low_exponent_control':'exact reconstruction rejected'})
    assert len({r['stdout_sha256'] for r in results})==1
    report={'source_pin':PIN,'source_sha256':SOURCE_SHA256,'helper_sha256':hashlib.sha256(helper.encode()).hexdigest(),
            'cross_configuration_outputs_identical':True,
            'scope':'finite internal helper tuples; public tan reachability and flags/errno not established',
            'mode_order':['RN','RD','RU','RZ'],'results':results,
            'fixtures_kind':'oracle-implied expected values, checked by reconstruction for these sampled tuples',
            'fixtures':{'shift_guard':{'c1':'0','c0':'1','h':'0x1p-128','l':'0x0p+0'},
            'low_exponent':{'c1':'0','c0':'8000000000000001','h':'0x1p-65','l':'0x1p-128'}}}
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
