/* Isolate each library call. The accurate path can call exit(1). */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <fenv.h>
#include <stdint.h>
#include <errno.h>
#include <math.h>
#include <mpfr.h>
#include <sys/wait.h>
#include <unistd.h>
extern float cr_compoundf(float,float);
typedef union {float f;uint32_t u;} bits;
int main(void) {
 const int modes[]={FE_TONEAREST,FE_UPWARD,FE_DOWNWARD,FE_TOWARDZERO};
 const mpfr_rnd_t rs[]={MPFR_RNDN,MPFR_RNDU,MPFR_RNDD,MPFR_RNDZ};
 const int p[]={1,-2,-3};
 mpfr_t a,b,z;mpfr_init2(a,256);mpfr_init2(b,24);mpfr_init2(z,24);
 assert(!mpfr_set_emin(-148)&&!mpfr_set_emax(128));
 puts("n,p,mode,want_bits,want_flags,exit,got_bits,got_flags,errno");
 for(int n=64;n<=127;n++)for(int j=0;j<3;j++){
  if((n*p[j])%2 || n*p[j]<-294) continue;
  int k=n*p[j]/2;
  float x=ldexpf(1,n),y=0.5f*p[j];
  assert(!mpfr_set_flt(a,x,MPFR_RNDN)&&!mpfr_add_ui(a,a,1,MPFR_RNDN)&&!mpfr_set_flt(b,y,MPFR_RNDN));
  for(int m=0;m<4;m++){
   bits ref={.f=ldexpf(1,k)};
   if(j==0&&m==1)ref.u++;
   if(j!=0&&m>=2)ref.u--;
   mpfr_clear_flags();
   int t=mpfr_pow(z,a,b,rs[m]);t=mpfr_subnormalize(z,t,rs[m]);
   int flags=FE_INEXACT|(mpfr_underflow_p()?FE_UNDERFLOW:0);
   assert(t&&mpfr_get_flt(z,rs[m])==ref.f);
   printf("%d,%d,%d,%08x,%d,",n,p[j],m,ref.u,flags);fflush(stdout);
   pid_t pid=fork();assert(pid>=0);
   if(pid==0){
    int saved=dup(STDOUT_FILENO);assert(saved>=0);
    assert(dup2(STDERR_FILENO,STDOUT_FILENO)>=0);
    assert(!fesetround(modes[m])&&!feclearexcept(FE_ALL_EXCEPT));errno=0;
    bits got={.f=cr_compoundf(x,y)};int e=errno,f=fetestexcept(FE_ALL_EXCEPT);
    dprintf(saved,"0,%08x,%d,%d\n",got.u,f,e);
    _exit(0);
   }
   int w;assert(waitpid(pid,&w,0)==pid && WIFEXITED(w));
   if(WEXITSTATUS(w))printf("%d,,,\n",WEXITSTATUS(w));
  }
 }
 return 0;
}
