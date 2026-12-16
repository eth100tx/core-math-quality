/* MIT, Copyright (c) 2026 eth100tx. See repository LICENSE. */
#include <fenv.h>
#include <errno.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <assert.h>
#pragma STDC FENV_ACCESS ON
typedef union { double f; uint64_t u; } D;
typedef union { float f; uint32_t u; } F;
typedef union { _Float16 f; uint16_t u; } H;
#define DECL(n,t) extern t n##_base(t,t),n##_trial(t,t)
DECL(hypot,double);
DECL(powf,float);
DECL(powf16,_Float16);
double prior(double,double);
static const int modes[]={FE_TONEAREST,FE_UPWARD,FE_DOWNWARD,FE_TOWARDZERO};
static const int seeds[]={0,FE_INEXACT,FE_INVALID|FE_DIVBYZERO|FE_UNDERFLOW};
static int initial;
static void reset(void){
  assert(feclearexcept(FE_ALL_EXCEPT)==0);
  if(initial) assert(feraiseexcept(initial)==0);
  errno=0;
}
static uint64_t state=88172645463325252ULL;
static uint64_t rng(void){
  state^=state<<13;state^=state>>7;state^=state<<17;return state;
}
static unsigned count[3],bits[3],flags[3],errors[3],lost[3];
#define DIFF(name,T,i,X,Y) do { \
  T x_=(X),y_=(Y);reset(); T a_={.f=name##_base(x_.f,y_.f)}; \
  int ea_=errno,fa_=fetestexcept(FE_ALL_EXCEPT); \
  reset(); T b_={.f=name##_trial(x_.f,y_.f)}; \
  int eb_=errno,fb_=fetestexcept(FE_ALL_EXCEPT); \
  if ((a_.u!=b_.u || ea_!=eb_ || fa_!=fb_) && bits[i]+flags[i]+errors[i]==0) \
    printf("first %s %llx %llx %llx/%llx flags=%x/%x errno=%d/%d\n",#name, \
    (unsigned long long)x_.u,(unsigned long long)y_.u,(unsigned long long)a_.u, \
    (unsigned long long)b_.u,fa_,fb_,ea_,eb_); \
  count[i]++; bits[i]+=a_.u!=b_.u; flags[i]+=fa_!=fb_; errors[i]+=ea_!=eb_; \
  lost[i]+=(fb_&initial)!=initial; \
} while(0)
static void compare(void){
  static const uint16_t y16[]={0x3400,0x3800,0x3a00,0x3c00,0x3d00,0x3e00,0x3f00,0x4000,
    0x4100,0x4200,0x4300,0x4400,0x4500,0x4600,0x4700,0xbc00,0x3c01,0x3bff};
  for(unsigned k=0;k<65536;k++){
    D x={.u=rng()},y={.u=rng()};DIFF(hypot,D,0,x,y);
    F a={.u=rng()},b={.u=rng()};DIFF(powf,F,1,a,b);
    b.u=k<<16;DIFF(powf,F,1,a,b);
    a.u=0x3f800000|(rng()&0x7fffff);b.u=0x3f800000|k;DIFF(powf,F,1,a,b);
    H h={.u=k},j={.u=rng()};DIFF(powf16,H,2,h,j);
    h.u=0x4000;j.u=k;DIFF(powf16,H,2,h,j);
    h.u=k;j.u=y16[k%18];DIFF(powf16,H,2,h,j);
  }
  for(unsigned k=0;k<4096;k++){
    F a={.f=(float)(1+k)/64},b={.f=2};DIFF(powf,F,1,a,b);
    for(int n=0;n<15;n++){
      H h={.u=8*k+1},j={.u=y16[n]};DIFF(powf16,H,2,h,j);
    }
  }
}
static void triples(int mode){
  double (*f[])(double,double)={prior,hypot_base,hypot_trial};
  unsigned n=0, bad[3]={0},ix[3]={0},other[3]={0},err[3]={0};
  int scale[]={-1074,-1022,0,969};
  for(int k=0;k<256;k++){
    uint64_t m=k==0?2:67108863-k,n0=m-1;
    uint64_t a=m*m-n0*n0,b=2*m*n0,c=m*m+n0*n0;
    assert((__uint128_t)a*a+(__uint128_t)b*b==(__uint128_t)c*c && c<(1ULL<<53));
    for(int l=0;l<4;l++){
      double x=scalbn((double)a,scale[l]),y=scalbn((double)b,scale[l]),z=scalbn((double)c,scale[l]);
      for(int swap=0;swap<2;swap++){
        n++;
        for(int j=0;j<3;j++){
          reset(); volatile double out=f[j](swap?-y:x,swap?x:y);
          int e=errno,s=fetestexcept(FE_ALL_EXCEPT);
          bad[j]+=out!=z;ix[j]+=(s&FE_INEXACT)!=(initial&FE_INEXACT);
          other[j]+=(s&~FE_INEXACT)!=(initial&~FE_INEXACT);err[j]+=e!=0;
        }
      }
    }
  }
  for(int j=0;j<3;j++)
    printf("triples %d %x %d %u %u %u %u %u\n",mode,initial,j,n,bad[j],ix[j],other[j],err[j]);
}
#ifdef BENCH
enum {N=4096, REPS=48};
static F fx[N],fy[N]; static H hx[N],hy[N]; static D dx[N],dy[N];
static volatile uint64_t sink;
static long long tick(void){
  struct timespec t;assert(clock_gettime(CLOCK_MONOTONIC_RAW,&t)==0);
  return (long long)t.tv_sec*1000000000+t.tv_nsec;
}
#define SPEED(T,X,Y,FN) do { \
  for(int r=0;r<REPS;r++) for(int k=0;k<N;k++){T x={.f=FN(X[k].f,Y[k].f)};sum+=x.u;} \
}while(0)
static double measure(int fn,int v){
  uint64_t sum=0;long long start=tick();
  if(fn==0){if(v)SPEED(D,dx,dy,hypot_trial);else SPEED(D,dx,dy,hypot_base);}
  if(fn==1){if(v)SPEED(F,fx,fy,powf_trial);else SPEED(F,fx,fy,powf_base);}
  if(fn==2){if(v)SPEED(H,hx,hy,powf16_trial);else SPEED(H,hx,hy,powf16_base);}
  long long stop=tick();sink=sum;return (stop-start)/(double)(N*REPS);
}
static void bench(void){
  assert(fesetround(FE_TONEAREST)==0);
  for(int set=0;set<3;set++){
    for(int k=0;k<N;k++){
      fx[k].u=0x3f800000|(rng()&0x7fffff);fy[k].u=0x3f800000|(rng()&0x7fffff);
      hx[k].u=0x3c00|(rng()&1023);hy[k].u=0x3c00|(rng()&1023);
      dx[k].f=fx[k].f;dy[k].f=fy[k].f;
      if(set==1 || (set==2 && (rng()&1)))fy[k].f=hy[k].f=2;
    }
    for(int fn=0;fn<3;fn++){
      if(!fn && set)continue;
      for(int r=-2;r<12;r++){
        int first=r&1; double a[2]; a[first]=measure(fn,first);
        uint64_t ref=sink;a[!first]=measure(fn,!first);assert(ref==sink);
        if(r>=0)printf("time %d %d %d %.5f %.5f\n",fn,set,r,a[0],a[1]);
      }
    }
  }
}
#endif
int main(void){
  for(int i=0;i<4;i++)for(int j=0;j<3;j++){
    assert(fesetround(modes[i])==0);initial=seeds[j];triples(i);compare();assert(fegetround()==modes[i]);
  }
  for(int i=0;i<3;i++)printf("diff %d %u %u %u %u %u\n",i,count[i],bits[i],flags[i],errors[i],lost[i]);
#ifdef BENCH
  bench();
#endif
}
