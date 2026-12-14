/* Compile separately from each of the three binary16 implementations.
   The comparison preserves raw half bits until after the flag snapshot. */
#include <stdint.h>
#include <stdio.h>
#include <fenv.h>
#include <assert.h>
#include <errno.h>
extern _Float16 cr_expf16(_Float16), cr_sinf16(_Float16), cr_logf16(_Float16);
extern _Float16 new_expf16(_Float16), new_sinf16(_Float16), new_logf16(_Float16);
typedef union { uint16_t u; _Float16 x; } half;
typedef struct { unsigned bits; int flags, err; } sample;
typedef _Float16 (*fun)(_Float16);
static sample get(fun f, half x) {
  assert(!feclearexcept(FE_ALL_EXCEPT));
  errno = E2BIG;
  half y = {.x=f(x.x)};
  int e=errno, flags=fetestexcept(FE_ALL_EXCEPT);
  return (sample){y.u,flags,e};
}
int main(void) {
  const int rounds[]={FE_TONEAREST,FE_UPWARD,FE_DOWNWARD,FE_TOWARDZERO};
  fun old[]={cr_expf16,cr_sinf16,cr_logf16}, fix[]={new_expf16,new_sinf16,new_logf16};
  int failed=0;
  puts("fn mode old_missing old_extra old_errno_nan new_missing new_extra new_errno_nan bad_nan_class finite_delta inf_delta old_inf_errno new_inf_errno");
  for(int j=0;j<3;j++)for(int m=0;m<4;m++){
    assert(!fesetround(rounds[m]));
    int miss[2]={0},extra[2]={0},err[2]={0},ie[2]={0},bad=0,delta=0,inf=0;
    for(unsigned u=0;u<65536;u++){
      unsigned v=u&32767;
      half x={.u=u};
      sample a=get(old[j],x),b=get(fix[j],x);
      if(v>0x7c00){
        for(int i=0;i<2;i++){
          sample z=i?b:a;
          int want=v<0x7e00?FE_INVALID:0;
          miss[i]+=!!(want & ~z.flags);
          extra[i]+=!!(z.flags & ~want);
          err[i]+=z.err!=E2BIG;
          bad+=(z.bits&32767)<0x7e00;
        }
      }else if(v==0x7c00){
        inf+=a.bits!=b.bits||a.flags!=b.flags;
        ie[0]+=a.err!=E2BIG;
        ie[1]+=b.err!=E2BIG;
      }else delta+=a.bits!=b.bits||a.flags!=b.flags||a.err!=b.err;
    }
    printf("%d %d %d %d %d %d %d %d %d %d %d %d %d\n",j,m,miss[0],extra[0],err[0],miss[1],extra[1],err[1],bad,delta,inf,ie[0],ie[1]);
    failed|=miss[1]|extra[1]|err[1]|bad|delta|inf;
  }
  return failed!=0;
}
