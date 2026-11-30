#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>
#include <mpfr.h>
static double dbl(uint64_t u){double x;memcpy(&x,&u,8);return x;}
static uint64_t bits(double x){uint64_t u;memcpy(&u,&x,8);return u;}
int main(void){
 mpfr_t x,y,z;mpfr_inits2(53,x,y,z,(mpfr_ptr)0);
 mpfr_rnd_t modes[]={MPFR_RNDN,MPFR_RNDZ,MPFR_RNDU,MPFR_RNDD};const char*names[]={"RN","RZ","RU","RD"};
 uint64_t a,b;char kind[32];mpfr_set_emin(-1073);mpfr_set_emax(1024);
 puts("x_bits,y_bits,mode,reference_bits");
 while(scanf("%" SCNx64 " %" SCNx64 " %31s",&a,&b,kind)==3){
  if(mpfr_set_d(x,dbl(a),MPFR_RNDN)||mpfr_set_d(y,dbl(b),MPFR_RNDN))return 2;
  for(int m=0;m<4;m++){
   int t=mpfr_pow(z,x,y,modes[m]);mpfr_subnormalize(z,t,modes[m]);
   printf("%016" PRIx64 ",%016" PRIx64 ",%s,%016" PRIx64 "\n",a,b,names[m],bits(mpfr_get_d(z,MPFR_RNDN)));
  }
 }
 mpfr_clears(x,y,z,(mpfr_ptr)0);return 0;
}
