#include "joint.h"
#include "stars.h"
using Field=vector<C>;
Field green(Box &g,double hs){
 Field x(g.V),v(g.V),r(g.V),a(g.V);
 double Q=m*m+6*hs+2*h;
 auto apply=[&](Field &v){
    for(int y=0;y<g.V;y++){
       C z=0;
       for(int i=0;i<4;i++){
          int w=g.dn[y][i];
          z+=(i<3?hs:h)*(g.U[y][i]*v[g.up[y][i]]+conj(g.U[w][i])*v[w]);
       }
       a[y]=Q*v[y]-z;
    }
 };
 r[0]=v[0]=1.;
 double rr=1;
 for(int k=0;k<512;k++){
    apply(v);double va=0;
    for(int i=0;i<g.V;i++)va+=real(conj(v[i])*a[i]);
    assert(va>0);double f=rr/va,s=0;
    for(int i=0;i<g.V;i++){
       x[i]+=f*v[i];r[i]-=f*a[i];s+=norm(r[i]);
    }
    if(s<1e-20){
       apply(x);a[0]-=1.;double sum=0;for(auto c:a)sum+=norm(c);
       assert(sum<2e-20);return x;
    }
    for(int i=0;i<g.V;i++)v[i]=r[i]+(s/rr)*v[i];
    rr=s;
 }
 abort();
}
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]);
 Box g(L,T);auto M=modes(g);
 vector<Vec> weights(g.N,Vec{1,0,0});
 for(auto &k:M)for(int x=0;x<g.N;x++)weights[x][1+k.j]+=k.phase[x].real()/(k.j?24.:6.);
 vector<vector<int>> order(1+3*L/2);
 for(int x=1;x<g.N;x++){
    int q=0;
    for(int i=0,j=x;i<3;i++,j/=L)q+=min(j%L,L-j%L);
    order[q].push_back(x);
 }
 int R=T/2+1;
 auto sample=[&](double hs){
    auto G=green(g,hs);
    vector<double> c(3*R);
    Field W(g.N);
    for(int sign:{1,-1}){
       W[0]=1.;
       for(int t=0;t<R;t++){
          int base=(sign*t+T)%T*g.N;
          if(t)W[0]*=sign>0?g.U[base-g.N][3]:conj(g.U[base][3]);
          for(int k=1;k<(int)order.size();k++)for(int x:order[k]){
             C z=0;
             for(int i=0,j=x;i<3;i++,j/=L){
                int r=j%L;
                if(!r)continue;
                double w=min(r,L-r)/double(k)*(2*r==L?.5:1);
                if(2*r<=L){
                   int p=g.dn[base+x][i];z+=w*W[p-base]*g.U[p][i];
                }
                if(2*r>=L)z+=w*W[g.up[base+x][i]-base]*conj(g.U[base+x][i]);
             }
             W[x]=z;
          }
          for(int x=0;x<g.N;x++)for(int j=0;j<3;j++)
             c[j*R+t]+=.5*weights[x][j]*real(W[x]*G[base+x]);
       }
    }
    return c;
 };
 for(auto &a:g.U)a.fill(1.);
 for(double hs:{h,1.44*h}){
    auto C0=sample(hs);
    for(int j=0;j<3;j++){
       double q=j?magnitude(M[j==1?0:6].q):0;
       double E=2*asinh(.5*sqrt((m*m+hs*q*q)/h));
       for(int t=0;t<R;t++){
          double F=cosh((T/2-t)*E)/(2*h*sinh(E)*sinh(T*.5*E));
          assert(abs(C0[j*R+t]-F)<1e-7);
       }
    }
 }
 FILE *f=fopen(argv[3],"rb");assert(f);
 bool test=true;
 while(fread(g.U.data(),sizeof(g.U[0]),g.V,f)==g.V){
    auto c=sample(h),v=sample(1.44*h);
    if(test){
       vector<C> w(g.V);
       for(int i=0;i<g.V;i++)w[i]=polar(1.,3*sin(i+.23*i*i));
       for(int i=0;i<g.V;i++)for(int j=0;j<4;j++)
          g.U[i][j]*=w[i]*conj(w[g.up[i][j]]);
       auto y=sample(h);for(int i=0;i<3*R;i++)assert(abs(y[i]-c[i])<1e-8);
       test=false;
    }
    for(auto z:c)printf("%.11g ",z);
    for(auto z:v)printf("%.11g ",z);
    printf("\n");
 }
 fclose(f);
}
