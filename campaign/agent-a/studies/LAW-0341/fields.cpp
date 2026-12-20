#include <bits/stdc++.h>
using namespace std;
struct Point {double t,x,y,z;bool source;};
bool before(const Point& p,const Point& q){
 double dt=p.t-q.t,dx=p.x-q.x,dy=p.y-q.y,dz=p.z-q.z;
 return dt*dt>dx*dx+dy*dy+dz*dz;
}
int main(){
 mt19937_64 rng(34108);uniform_real_distribution<double> U;
 const double pi=acos(-1),beta=4/sqrt(6);
 cout<<setprecision(12);
 for(double rho:{256.,1024.,4096.}){
   double ell=pow(rho,-.25);
   vector<double> ks={.4,.25};if(ell<=.125)ks.push_back(.125);
   if(find(ks.begin(),ks.end(),ell)==ks.end())ks.push_back(ell);
   vector<vector<double>> w;
   for(double k:ks){
     double e=pow(ell/k,4);
     vector<double> l={1,-9,16,-8,0};
     vector<double> r;
     for(int i=0;i<24000;i++){
       r.push_back(e*l[0]);
       for(int j=0;j<4;j++) l[j]=(1-e)*l[j]+e*l[j+1];
     }
     w.push_back(move(r));
   }
   poisson_distribution<int> pois(16*rho*pi/24);
   for(int j=0;j<192;j++){
     int N=pois(rng);vector<Point> p;int active=0;
     for(int i=0;i<N;i++){
       double v=2*sqrt(sqrt(U(rng))),u=v*(1-cbrt(U(rng))),z=2*U(rng)-1,th=2*pi*U(rng);
       double R=(v-u)/2,r=R*sqrt(1-z*z);
       if(u>.25) continue;
       bool h=v>=1 && z>=.5;
       active+=h;
       p.push_back({(u+v)/2,r*cos(th),r*sin(th),R*z,h});
     }
     sort(p.begin(),p.end(),[](auto& x,auto& y){return x.t>y.t;});
     p.push_back({0,0,0,0,false});
     int n=p.size(),m=ks.size(),links=0;
     vector<array<double,4>> f(n);
     vector<double> one(m),res(m);
     vector<int> reach;
     for(int i=0;i<n;i++){
       vector<int> preds;
       for(int a:reach) if(before(p[a],p[i]))preds.push_back(a);
       if(!p[i].source && preds.empty())continue;
       reach.push_back(i);
       array<long double,4> acc={};
       for(int t=0;t<m;t++)f[i][t]=p[i].source;
       for(int a:preds){
         int rank=0;
         for(auto it=preds.rbegin();it!=preds.rend()&&*it>a;it++)rank+=before(p[a],p[*it]);
         if(j<2){
           int direct=0;for(int b=a+1;b<i;b++)direct+=before(p[a],p[b])&&before(p[b],p[i]);
           assert(direct==rank);
         }
         if(i==n-1&&p[a].source&&rank==0)links++;
         for(int t=0;t<m;t++){
            double c=w[t].at(rank);f[i][t]+=c*f[a][t];acc[t]+=(long double)c*f[a][t];
            if(i==n-1&&p[a].source)one[t]+=c;
         }
       }
       for(int t=0;t<m;t++)res[t]=max(res[t],double(abs(f[i][t]-p[i].source-acc[t])/(1+abs(acc[t]))));
     }
     for(int t=0;t<m;t++){
       double factor=ks[t]*ks[t]/beta;
       cout<<int(rho)<<' '<<j<<' '<<N<<' '<<active<<' '<<links<<' '<<links*ell*ell/(2*pi*sqrt(6))<<' '<<ks[t]<<' '<<factor*f.back()[t]<<' '<<factor*one[t]<<' '<<res[t]<<'\n';
     }
   }
 }
}
