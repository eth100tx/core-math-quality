#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <fenv.h>
#include <errno.h>
#pragma STDC FENV_ACCESS ON
extern double cr_pow_before(double,double),cr_pow_after(double,double);
static uint64_t bits(double d){uint64_t u;memcpy(&u,&d,8);return u;}
int main(void){
 const double xs[]={-0.,-0x1p-1074,-0x1p-1022,-0x1p-512,-.5,-1.,-0x1.0000000000001p0,-1.5,-2.,-3.,-0x1p512,-0x1.fffffffffffffp1023};
 const double ys[]={-34.,-33.,-5.,-3.,-2.,-1.,-0.,0.,1.,2.,3.,5.,33.,34.,0x1p52,0x1.0000000000001p52,0x1p53};
 int modes[]={FE_TONEAREST,FE_DOWNWARD,FE_UPWARD,FE_TOWARDZERO};unsigned count=0,bad=0;
 for(unsigned i=0;i<sizeof(xs)/sizeof(*xs);i++)for(unsigned j=0;j<sizeof(ys)/sizeof(*ys);j++)for(int m=0;m<4;m++){
  fesetround(modes[m]);feclearexcept(FE_ALL_EXCEPT);errno=0;
  double a=cr_pow_before(xs[i],ys[j]);int ae=errno,af=fetestexcept(FE_ALL_EXCEPT);
  feclearexcept(FE_ALL_EXCEPT);errno=0;
  double b=cr_pow_after(xs[i],ys[j]);int be=errno,bf=fetestexcept(FE_ALL_EXCEPT);
  count++;if(bits(a)!=bits(b)||ae!=be||af!=bf){bad++;printf("DIFF x=%a y=%a mode=%d before=%a after=%a flags=%x/%x errno=%d/%d\n",xs[i],ys[j],modes[m],a,b,af,bf,ae,be);}
 }
 fesetround(FE_TONEAREST);printf("observations=%u before_after_differences=%u\n",count,bad);return bad?1:0;
}
