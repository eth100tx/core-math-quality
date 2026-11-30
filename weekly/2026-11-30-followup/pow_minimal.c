#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fenv.h>
#include <errno.h>
#pragma STDC FENV_ACCESS ON
extern double cr_pow(double,double);
int main(int argc,char **argv){
 if(argc!=3)return 2;
 double x=strtod(argv[1],0),y=strtod(argv[2],0);
 double (*volatile fn)(double,double)=cr_pow;
 int modes[]={FE_TONEAREST,FE_DOWNWARD,FE_UPWARD,FE_TOWARDZERO};
 for(int i=0;i<4;i++){
  fesetround(modes[i]);feclearexcept(FE_ALL_EXCEPT);errno=0;
  double z=fn(x,y);int e=errno,f=fetestexcept(FE_ALL_EXCEPT);
  printf("mode=%d x=%a y=%a got=%a flags=%x errno=%d\n",modes[i],x,y,z,f,e);
 }
 return 0;
}
