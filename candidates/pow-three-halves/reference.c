/* Independent MPFR reference only: no CORE-MATH code is linked. */
#include <mpfr.h>
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
#include <string.h>
int main(void) {
  mpfr_t x,cube,y,p,s;
  mpfr_inits2(160,x,cube,y,(mpfr_ptr)0);
  mpfr_inits2(53,p,s,(mpfr_ptr)0);
  mpfr_set_d(y,1.5,MPFR_RNDN);
  mpfr_rnd_t modes[4]={MPFR_RNDN,MPFR_RNDD,MPFR_RNDU,MPFR_RNDZ};
  uint64_t bits; unsigned count=0;
  while(scanf("%" SCNx64,&bits)==1) {
    if(++count>10000) return 9;
    double d;memcpy(&d,&bits,8);
    if(mpfr_set_d(x,d,MPFR_RNDN)!=0) return 10;
    /* At most 159 significand bits in x^3; MPFR exponent range is ample. */
    if(mpfr_pow_ui(cube,x,3,MPFR_RNDN)!=0) return 11;
    for(int m=0;m<4;m++) {
      int a=mpfr_pow(p,x,y,modes[m]);
      int b=mpfr_sqrt(s,cube,modes[m]);
      double pd=mpfr_get_d(p,MPFR_RNDN),sd=mpfr_get_d(s,MPFR_RNDN);
      uint64_t pb,sb;memcpy(&pb,&pd,8);memcpy(&sb,&sd,8);
      printf("%d %016" PRIx64 " %016" PRIx64 " %d %d\n",m,pb,sb,(a>0)-(a<0),(b>0)-(b<0));
    }
  }
  mpfr_clears(x,cube,y,p,s,(mpfr_ptr)0);
  return ferror(stdin)?12:0;
}
