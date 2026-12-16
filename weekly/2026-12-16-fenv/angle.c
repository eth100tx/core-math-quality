/* MIT, Copyright (c) 2026 eth100tx. See repository LICENSE. */
#include <assert.h>
#include <fenv.h>
#include <stdint.h>
#include <stdio.h>
#include <errno.h>
#include <time.h>
#pragma STDC FENV_ACCESS ON
typedef union {double f; uint64_t u;} D;
double base(double,double),trial(double,double);
static uint64_t seed=2517;
static uint64_t rng(void){seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;return seed;}
static int seeds[]={0,FE_INEXACT,FE_OVERFLOW|FE_DIVBYZERO,FE_UNDERFLOW|FE_INVALID};
static int modes[]={FE_TONEAREST,FE_UPWARD,FE_DOWNWARD,FE_TOWARDZERO};
static int count,bits,flags,errors,lost;
static void reset(int s){
  assert(feclearexcept(FE_ALL_EXCEPT)==0);
  if(s)assert(feraiseexcept(s)==0);
  errno=0;
}
static void compare(D y,D x,int s){
  reset(s);D a={.f=base(y.f,x.f)};int ea=errno,fa=fetestexcept(FE_ALL_EXCEPT);
  reset(s);D b={.f=trial(y.f,x.f)};int eb=errno,fb=fetestexcept(FE_ALL_EXCEPT);
  count++;bits+=a.u!=b.u;flags+=fa!=fb;errors+=ea!=eb;lost+=(fb&s)!=s;
}
#ifdef BENCH
enum {N=1024};
static D ys[N],xs[N];
static volatile uint64_t sink;
static int64_t tick(void){
  struct timespec ts;assert(clock_gettime(CLOCK_MONOTONIC_RAW,&ts)==0);
  return (int64_t)ts.tv_sec*1000000000+ts.tv_nsec;
}
static double measure(double (*f)(double,double),int reps){
  uint64_t sum=0;int64_t start=tick();
  for(int i=0;i<reps;i++)for(int k=0;k<N;k++){D z={.f=f(ys[k].f,xs[k].f)};sum+=z.u;}
  int64_t end=tick();sink=sum;return (double)(end-start)/(reps*N);
}
static void bench(void){
  assert(fesetround(FE_TONEAREST)==0);reset(0);
  for(int set=0;set<3;set++){
    for(int k=0;k<N;k++){
      xs[k].u=0x3ff0000000000000ULL|(rng()>>12);
      ys[k].u=0x3ff0000000000000ULL|(rng()>>12);
      if(set==1)ys[k].u-=128ULL<<52;
      if(set==2)xs[k].u-=128ULL<<52;
    }
    double (*f[])(double,double)={base,trial};
    for(int i=-2;i<12;i++){
      int j=i&1,n=set==0?128:set==1?16:4;double t[2];
      t[j]=measure(f[j],n);uint64_t ref=sink;t[!j]=measure(f[!j],n);assert(ref==sink);
      if(i>=0)printf("time 3 %d %d %.5f %.5f\n",set,i,t[0],t[1]);
    }
  }
}
#endif
int main(void){
  for(int i=0;i<4;i++)for(int j=0;j<4;j++){
    assert(fesetround(modes[i])==0);
    for(int k=0;k<8192;k++){
      D y={.u=rng()},x={.u=rng()};compare(y,x,seeds[j]);
      y.u=0x37f0000000000000ULL|(rng()>>12);
      x.u=0x3ff0000000000000ULL|(rng()>>12);
      compare(y,x,seeds[j]);compare(x,y,seeds[j]);
      y.u=(uint64_t)k+1;compare(y,x,seeds[j]);
    }
    assert(fegetround()==modes[i]);
  }
  printf("diff 3 %d %d %d %d %d\n",count,bits,flags,errors,lost);
#ifdef BENCH
  bench();
#endif
}
