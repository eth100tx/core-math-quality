"""Prepare the atan2 cleanup experiment in a fresh directory."""
from pathlib import Path
import difflib, hashlib, sys
src, work = map(Path,sys.argv[1:])
work.mkdir()
path='src/binary64/atan2/atan2.c'
old=(src/path).read_bytes()
header=(src/path).with_name("tint.h").read_bytes()
for b,h in [(old,'ca8a0c9ed609adefa0c397fed2cf2c54662cee176f039132080388267b1af1f9'),
            (header,'4be516865422d0722aef3eb8f1a31b5ae9dd8bb961879a59472bed9a234723b7')]:
    if hashlib.sha256(b).hexdigest()!=h:raise ValueError('source drift')
(work/'tint.h').write_bytes(header)
(work/'base.c').write_bytes(old)
s=old.decode()
v=s.replace('  int overflow = fetestexcept (FE_OVERFLOW);\n','')
v=v.replace('''  if (!overflow)
    feclearexcept (FE_OVERFLOW);
  if (!underflow)
    feclearexcept (FE_UNDERFLOW);
#ifdef CORE_MATH_SUPPORT_ERRNO
  else''','''  /* feholdexcept cleared the flags. feupdateenv restores caller flags. */
  feclearexcept (FE_OVERFLOW | (underflow ? 0 : FE_UNDERFLOW));
#ifdef CORE_MATH_SUPPORT_ERRNO
  if (underflow)''')
(work/'trial.c').write_bytes(v.encode())
diff=''.join(difflib.unified_diff(s.splitlines(True),v.splitlines(True),'a/'+path,'b/'+path))
(work/'atan2.diff').write_bytes(diff.encode())
print(hashlib.sha256(diff.encode()).hexdigest())
