#include <cstdio>
#include <vector>
#include <cmath>
using V=std::vector<int>;
void print(const V& a){bool sep=false;for(auto i:a){if(sep)printf(" ");printf("%d",i);sep=true;}puts("");}
int main(){
for(int n=6;n<=8;n++){
 std::vector<V> v;
 for(int i=0;i<std::pow(5,n);i++){
   V a(n);
   int t=i;bool mir=true,anti=true;
   for(auto& r:a){r=t%5-2;t/=5;}
   for(int j=0;j<n;j++){mir&=a[j]==a[n-1-j];anti&=a[j]==-a[n-1-j];}
   if(!mir&&!anti&&a[0]>0&&a[n-1])v.push_back(a);
 }
 printf("n=%d vectors=%zu\n",n,v.size());
 V x(2*n-1),y(2*n-1);double best=0;int found=0;V aa,bb,xx,yy;
 for(int i=0;i<int(v.size());i++){
    V a=v[i];
    for(int j=i;j<int(v.size());j++){
      auto &b=v[j];int t=0,m=0,o=0,k=0;
      x.assign(2*n-1,0);y.assign(2*n-1,0);
      for(int u=0;u<n;u++)for(int h=0;h<n;h++){
        x[u+h]+=a[u]*b[h];
        y[u+h]+=a[u]*b[n-h-1];
      }
      for(int h=0;h<2*n-1;h++){
         int p=h+1-n;
         t+=p*x[h]*x[h];m+=p*y[h]*y[h];o+=p*p*(x[h]*x[h]-y[h]*y[h]);
         if(h)k+=x[h]*x[h-1];
      }
      if(t||m||o||!k)continue;found++;
      double d=0,N=0;
      for(int h=0;h<2*n-1;h++){
        int u=x[h]*x[h],w=y[h]*y[h];
        if(u)d+=u*log(u);
        if(w)d-=w*log(w);
        N+=u;
      }
      if(fabs(d)/N>best){best=fabs(d)/N;aa=a;bb=b;xx=x;yy=y;}
    }
 }
 printf("found %d, best %.10f\n",found,best);
 if(found){print(aa);print(bb);print(xx);print(yy);}
 if(best>.03)break;
 fflush(stdout);
}
}
