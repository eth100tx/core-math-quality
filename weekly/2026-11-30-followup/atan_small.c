#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <mpfr.h>
int main(int argc,char**argv){
 int p=argc==2?atoi(argv[1]):0;if(p<2||p>11)return 2;
 mpfr_t x,y,l,h;mpfr_inits2(128,x,y,l,h,(mpfr_ptr)0);
 unsigned n=1u<<(p-1),hits=0,ones=0;uint64_t count=0;char a[130],b[130];
 puts("p,mx,my,e,bit,run,round_bit");
 for(unsigned mx=0;mx<n;mx++){
  mpfr_set_ui_2exp(x,n+mx,-p,MPFR_RNDN);
  for(int e=0;e<=p+1;e++)for(unsigned my=0;my<n;my++){
   mpfr_set_ui_2exp(y,n+my,-p-e,MPFR_RNDN);
   mpfr_atan2(l,y,x,MPFR_RNDD);mpfr_atan2(h,y,x,MPFR_RNDU);
   mpfr_exp_t el,eh;mpfr_get_str(a,&el,2,128,l,MPFR_RNDZ);mpfr_get_str(b,&eh,2,128,h,MPFR_RNDZ);
   int run=0;while(p+1+run<128&&a[p+1+run]==a[p+1])run++;
   if(el!=eh||p+1+run>=128||memcmp(a,b,p+2+run))return 3;
   if(run>=2*p){printf("%d,%u,%u,%d,%c,%d,%c\n",p,mx,my,e,a[p+1],run,a[p]);hits++;ones+=a[p+1]=='1';}
   count++;
  }
  if(mx%64==0)fprintf(stderr,"p=%d mx=%u/%u checked=%llu\n",p,mx,n,(unsigned long long)count);
 }
 fprintf(stderr,"COMPLETE p=%d checked=%llu hits=%u ones=%u\n",p,(unsigned long long)count,hits,ones);
 mpfr_clears(x,y,l,h,(mpfr_ptr)0);return 0;
}
