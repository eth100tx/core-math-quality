#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <mpfr.h>
/* Positive exact dyadic inputs. Directed intervals certify a common binary
 * prefix and the first differing bit after the run. No sampled completeness. */
int main(void) {
 mpfr_t y,x,lo,hi;mpfr_inits2(2048,y,x,lo,hi,(mpfr_ptr)0);
 int p;char ys[512],xs[512];unsigned count=0;
 puts("p,y,x,bit,run,exponent");
 while(scanf("%d %511s %511s",&p,ys,xs)==3){
  if(p<2||p>113||mpfr_set_str(y,ys,0,MPFR_RNDN)||mpfr_set_str(x,xs,0,MPFR_RNDN)||mpfr_sgn(y)<=0||mpfr_sgn(x)<=0||mpfr_min_prec(y)>p||mpfr_min_prec(x)>p)return 2;
  mpfr_atan2(lo,y,x,MPFR_RNDD);mpfr_atan2(hi,y,x,MPFR_RNDU);
  mpfr_exp_t el,eh;char *a=mpfr_get_str(NULL,&el,2,2048,lo,MPFR_RNDZ),*b=mpfr_get_str(NULL,&eh,2,2048,hi,MPFR_RNDZ);
  int n=0;while(p+1+n<2048&&a[p+1+n]==a[p+1])n++;
  if(el!=eh||p+1+n>=2048||memcmp(a,b,p+2+n)){fprintf(stderr,"uncertified %s %s\n",ys,xs);return 3;}
  printf("%d,%s,%s,%c,%d,%ld\n",p,ys,xs,a[p+1],n,(long)el);count++;
  mpfr_free_str(a);mpfr_free_str(b);
 }
 fprintf(stderr,"certified %u added rows\n",count);mpfr_clears(y,x,lo,hi,(mpfr_ptr)0);return 0;
}
