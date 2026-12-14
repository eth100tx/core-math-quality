#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <fenv.h>
#include <errno.h>
#include <inttypes.h>
#include <mpfr.h>
#pragma STDC FENV_ACCESS ON
extern double cr_pow(double,double);
static double dbl(uint64_t u){double d;memcpy(&d,&u,8);return d;}
static uint64_t bits(double d){uint64_t u;memcpy(&u,&d,8);return u;}
int main(int argc, char **argv){
 double (*volatile call)(double,double) = cr_pow;
 int fault = argc>1 ? argv[1][0] : 0;
 int fm[]={FE_TONEAREST,FE_TOWARDZERO,FE_UPWARD,FE_DOWNWARD};
 mpfr_rnd_t rm[]={MPFR_RNDN,MPFR_RNDZ,MPFR_RNDU,MPFR_RNDD};
 const char *names[]={"RN","RZ","RU","RD"};
 mpfr_t x,y,lo,hi,lim;mpfr_inits2(1024,x,y,lo,hi,lim,(mpfr_ptr)0);
 uint64_t ux,uy;char kind[32];unsigned n=0,bad=0,unknown=0,certified=0;
 puts("x_bits,y_bits,kind,mode,result_bits,expected_bits,oracle,flags,errno,match");
 while(scanf("%" SCNx64 " %" SCNx64 " %31s",&ux,&uy,kind)==3){
  double dx=dbl(ux),dy=dbl(uy);if(!(dx>0)||!isfinite(dx)||!isfinite(dy))return 2;
  mpfr_set_d(x,dx,MPFR_RNDN);mpfr_set_d(y,dy,MPFR_RNDN);
  mpfr_pow(lo,x,y,MPFR_RNDD);mpfr_pow(hi,x,y,MPFR_RNDU);
  int extreme=0;mpfr_set_ui_2exp(lim,1,1024,MPFR_RNDN);if(mpfr_cmp(lo,lim)>0)extreme=1;
  mpfr_set_ui_2exp(lim,1,-1075,MPFR_RNDN);if(mpfr_cmp(hi,lim)<0)extreme=-1;
  for(int m=0;m<4;m++){
   uint64_t a=bits(mpfr_get_d(lo,rm[m])),b=bits(mpfr_get_d(hi,rm[m]));
   if(extreme==1)a=b=(m==0||m==2)?UINT64_C(0x7ff0000000000000):UINT64_C(0x7fefffffffffffff);
   if(extreme==-1)a=b=m==2?1:0;
   if(fesetround(fault=='r'?fm[0]:fm[m])||fegetround()!=(fault=='r'?fm[0]:fm[m])||feclearexcept(FE_ALL_EXCEPT))return 3;
   errno=0;double got=call(dx,dy);int er=errno,fl=fetestexcept(FE_ALL_EXCEPT);uint64_t g=bits(got) ^ (fault=='b');
   if(fegetround()!=(fault=='r'?fm[0]:fm[m])||fesetround(FE_TONEAREST))return 5;
   int known=a==b,match=known&&g==a;unknown+=!known;bad+=known&&!match;n++;
   /* This is a count, not a negative control. verify.py exercises mutated
    * result and rounding-mode observations through the comparison path. */
   certified+=known;
   printf("%016" PRIx64 ",%016" PRIx64 ",%s,%s,%016" PRIx64 ",%016" PRIx64 ",%s,%x,%d,%d\n",ux,uy,kind,names[m],g,a,known?"certified":"unknown",fl,er,match);
  }
 }
 fprintf(stderr,"observations=%u mismatches=%u unresolved=%u certified_observations=%u mpfr=%s\n",n,bad,unknown,certified,mpfr_get_version());
 mpfr_clears(x,y,lo,hi,lim,(mpfr_ptr)0);return bad||unknown?1:0;
}
