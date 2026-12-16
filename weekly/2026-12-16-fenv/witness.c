#include <fenv.h>
#include <errno.h>
#include <stdio.h>
#pragma STDC FENV_ACCESS ON
double cr_hypot(double,double);
int main(void) {
  const int rounds[] = {FE_TONEAREST, FE_UPWARD, FE_DOWNWARD, FE_TOWARDZERO};
  for (int i=0;i<4;i++) {
    if (fesetround(rounds[i]) || feclearexcept(FE_ALL_EXCEPT)) return 2;
    errno=0;
    volatile double z=cr_hypot(3.,4.);
    int e=errno, f=fetestexcept(FE_ALL_EXCEPT);
    printf("%d %a inexact=%d other=%x errno=%d\n",i,z,!!(f&FE_INEXACT),f&~FE_INEXACT,e);
  }
}
