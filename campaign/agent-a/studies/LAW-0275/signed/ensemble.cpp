// Homogeneous causal past update. One record per attempted history, binary64.
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <vector>
#include <cstdlib>
#include <algorithm>
#include <random>
using namespace std;
constexpr double R=1./3400, pi=3.141592653589793;
struct Step {double a,eta,weight,base;};
int main(int argc,char** argv){
 if(argc!=6)return 1;
 int count=atoi(argv[1]),k=atoi(argv[2]),age=atoi(argv[3]),N=k*age;
 mt19937_64 rng(atoi(argv[4]));
 normal_distribution<double> normal;
 double flag=atof(argv[5]),h=1./k;
 vector<Step> steps(N+1);
 for(int j=0;j<=N;j++){
  double a=exp((j-N)*h),m=a*exp(-h/2);
  steps[j]={a,h*m/sqrt(m+R),pow(m,4),(a+R)/pow(a,4)};
 }
 const double a=steps[0].a,H=sqrt(R)/a/a;
 const double J0=a*a*a/H/5,J1=J0/(a*H*6),J2=2*J1/(a*H*7),J3=3*J2/(a*H*8);
 vector<double> E(N+1),D(N+1),L(N+1);
 for(int row=0;row<count;row++){
  double f=flag<0?-flag*generate_canonical<double,53>(rng):flag;
  double j0=J0,j1=J1,j2=J2,j3=J3;
  double vol=4*pi/3*j3,S=sqrt(vol)*normal(rng);
  double result[36]={};result[0]=f;
  int i=0;
  for(;i<=N;i++){
   auto st=steps[i];
   if(i){
    // constant H/H_ref over this step. Shift old moments and add midpoint shell.
    double dx=st.eta*sqrt(steps[i-1].base)/E[i-1],w=st.weight*dx;
    double dj=dx*(3*j2+dx*(3*j1+dx*(j0+w/8)));
    j3+=dj;
    j2+=dx*(2*j1+dx*(j0+w/4));
    j1+=dx*(j0+w/2);j0+=w;
    double dv=4*pi/3*dj;
    vol+=dv;S+=sqrt(dv)*normal(rng);
   }
   L[i]=f*S/(3*vol);
   double F=st.base+L[i];
   if(!(F>0 && isfinite(F)))break;
   E[i]=sqrt(F);
   if(i==0) result[2]=L[i]/st.base;
   if(i==N-lround(log(1090.95)*k))result[3]=L[i]/st.base;
  }
  result[1]=(i-N)*h;
  if(i>N){
   D[N]=0;
   for(int j=N-1;j>=N-8*k;j--)
      D[j]=D[j+1]+h*E[N]/2*(1/(steps[j].a*E[j])+1/(steps[j+1].a*E[j+1]));
   auto interp=[&](const vector<double>& x,double t){
     double s=N-t*k;int b=int(s);return b>=N?x[N]:x[b]+(x[b+1]-x[b])*(s-b);
   };
   result[4]=L[N]/(E[N]*E[N]);
   int p=5;
   for(double t:{.1,.02})result[p++]=log(interp(E,t)/E[N])/t-1;
   for(double z:{.51,.706,.934,1.321,1.484,2.33}){
     result[p++]=interp(D,log1p(z));result[p++]=E[N]/interp(E,log1p(z));
   }
   for(double z:{.07,.2,.35,.55,.9,1.5})result[p++]=interp(E,log1p(z))/E[N];
   result[p++]=interp(D,log(1090.95));
   for(double z:{0.,.5,1.,2.,5.}){
     double t=log1p(z),l=interp(L,t),prev=interp(L,t+.1);
     result[p++]=l/(E[N]*E[N]);
     result[p++]=l==0?0:-1+(prev-l)/(.3*l);
   }
   if(p!=36)return 2;
  }
  if(fwrite(result,sizeof(double),36,stdout)!=36)return 3;
 }
}
