"""Build experimental copies and exact diffs. No source edits."""
from pathlib import Path
import hashlib, difflib, sys

src, parent, work = map(Path, sys.argv[1:])
work.mkdir()
pins = {
    'hypot': ('src/binary64/hypot/hypot.c','6ca829220bd799d4d370f5e12fec8560aeb4a25a4954f0bb9ea9713b34d1cdc2'),
    'powf': ('src/binary32/pow/powf.c','d70733d72a94ff9809f6e03bb512acf957f2d8773de170b85dce58889e160caa'),
    'powf16': ('src/binary16/pow/powf16.c','50fd7ccbb62234800d30ec174554381ed1e723e7433e7ab1bac5816084412463')
}

def read(path, digest):
    b = path.read_bytes()
    if hashlib.sha256(b).hexdigest() != digest:
        raise ValueError('Unexpected source ' + path.name)
    return b.decode()

def change(s, a, b):
    if s.count(a) != 1:
        raise ValueError(a)
    return s.replace(a,b)

before = read(parent, '71d47330651a699e1b2791d7654cd4683f55b203bcc425b5b48f2fa2a5b379d0')
(work/'before.c').write_bytes(before.encode())
for name,(path,digest) in pins.items():
    old = read(src/path, digest)
    if name == 'hypot':
        start = '  double x2 = x*x, dx2 ='
        new = change(old,start,'''#ifdef CORE_MATH_CHECK_INEXACT
  /* The reciprocal below can be inexact even for an exact triple. */
  volatile fexcept_t saved = get_flags();
#endif
''' + start)
        new = change(new,'    volatile fexcept_t flag = get_flags();\n    thd.f', '''#ifdef CORE_MATH_CHECK_INEXACT
    fexcept_t flag = saved;
#else
    volatile fexcept_t flag = get_flags();
#endif
    thd.f''')
    else:
        new = change(old,'  volatile FLAG_T flag = get_flag ();\n','')
        if name == 'powf':
            start = '  uint64_t m = tx.u & ~(uint64_t)0>>12;'
            # The exactness classifier uses the original binary32 encoding.
            new = change(new,start,'''  /* |x| = 1 returned above. Match the early rejection in is_exact. */
  b32u32_u wy = {.f = y0};
  FLAG_T flag = {0};
  if (__builtin_expect ((wy.u & 0xffff) == 0, 0)) {
    volatile FLAG_T saved = get_flag ();
    flag = saved;
  }
''' + start)
        else:
            start = '\tuint64_t isex = is_exact(vx, vy);'
            new = change(new,start,'''	/* Only the S_2/S_3 codes can reach set_flag. Save before
	   is_exact, which may convert a fractional product to int. */
	FLAG_T flag = {0};
	if (__builtin_expect ((vy.u & 0xff) == 0, 0)) {
		volatile FLAG_T saved = get_flag ();
		flag = saved;
	}
''' + start)
    (work/(name+'-base.c')).write_bytes(old.encode())
    (work/(name+'-trial.c')).write_bytes(new.encode())
    diff = ''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+path,'b/'+path))
    (work/(name+'.diff')).write_bytes(diff.encode())
    print(name, hashlib.sha256(diff.encode()).hexdigest())
