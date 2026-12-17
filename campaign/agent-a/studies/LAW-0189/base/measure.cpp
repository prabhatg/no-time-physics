#include "box.h"
using V=vector<Z>;
struct Face{int origin[16],n=0;C val[16];};
struct M:B{
 vector<Face> links;vector<int> num;
 vector<I> fwd,back;
 vector<U4> link;
 M(int l,int t):B(l,t),links(F),num(F,-1),fwd(N),back(N),link(N){
  for(int i=0;i<N;i++)num[level[0][i]]=i;
  for(int i=0;i<N;i++)for(int j=0;j<4;j++){int x=level[0][i];int y=num[up[up[x][j]][j]];fwd[i][j]=y;back[y][j]=i;}
 }
 void setup(){
  for(auto &f:links)f.n=0;
  for(int v=0;v<N;v++){
   int start=level[0][v];
   for(int j=0;j<4;j++)link[v][j]=U[start][j]*U[up[start][j]][j];
   int nodes[81]={start};C w[81]={1.};
   for(int i=1;i<81;i++){
    C s=0;int k=0,x=0;
    for(int j=0,r=1;j<4;j++,r*=3){
     int e=(i/r)%3;if(!e)continue;
     k++;int pre=i-e*r,y=nodes[pre];
     if(e==1){x=up[y][j];s+=w[pre]*conj(U[y][j]);}
     else{x=dn[y][j];s+=w[pre]*U[x][j];}
    }
    w[i]=s/(2.*k);nodes[i]=x;
    auto &f=links[x];int pos=f.n++;f.val[pos]=sqrt(wt[k])*w[i];f.origin[pos]=v;
   }
  }
 }
 void H(const V&v,V&out,double shift=0){
  for(int i=0;i<N;i++)for(int k=0;k<2;k++)out[i][k]=(d+shift)*v[i][k];
  for(auto &f:links)if(f.n){
   Z z={};for(int k=0;k<f.n;k++)add(z,f.val[k],v[f.origin[k]]);
   for(int k=0;k<f.n;k++)add(out[f.origin[k]],-conj(f.val[k]),z);
  }
 }
 double scalar(const V&x,const V&y){double s=0;for(int i=0;i<N;i++)s+=real(dot(x[i],y[i]));return s;}
 V solve(int root,double shift=0){
  V x(N),r(N),z(N);
  r[root][0]=1;r[fwd[root][2]][1]=1;V l=r;double rr=2;
  for(int j=0;j<300&&rr>1e-20;j++){
   H(l,z,shift);double step=rr/scalar(l,z);
   for(int i=0;i<N;i++){add(x[i],step,l[i]);add(r[i],-step,z[i]);}
   double q=scalar(r,r);for(int i=0;i<N;i++)for(int k=0;k<2;k++)l[i][k]=r[i][k]+(q/rr)*l[i][k];
   rr=q;
  }
  H(x,z,shift);z[root][0]-=1.;z[fwd[root][2]][1]-=1.;assert(scalar(z,z)<1e-18);
  return x;
 }
 vector<C> dress(int root,double &resid){
  vector<C> w(N,1.);
  // covariant tree rooted at same chosen spatial corner on each time slice
  int S=L*L*L;
  for(int t=0;t<T;t++)for(int x=0;x<S;x++){
   int a=root%S+t*S;
   int off=0;
   for(int j=0,q=x;j<3;j++,q/=L){
    for(int k=0;k<q%L;k++){int z=fwd[a][j];w[z]=w[a]*link[a][j];a=z;}
    off+=q%L;
   }
  }
  for(int step=0;step<320;step++){
   resid=0;
   for(int i=0;i<N;i++){
    C z=0;for(int j=0;j<3;j++)z+=w[fwd[i][j]]*conj(link[i][j])+w[back[i][j]]*link[back[i][j]][j];
    resid+=pow(imag(z*conj(w[i])),2);z/=abs(z);
    if(step%4==3)w[i]=z;else w[i]=z*z*conj(w[i])/abs(w[i]);
   }
   resid=sqrt(resid/N);if(resid<1e-9)break;
  }
  return w;
 }
 vector<double> measure(int root,bool heavy=false){
  setup();V G=solve(root,heavy?.08:0);double resid;
  auto g=dress(root,resid);
  int S=L*L*L;vector<C> C0(T),line(T),fixed(T);
  for(int v=0;v<N;v++)C0[v/S]+=g[v]*link[v][3]*conj(g[fwd[v][3]]);
  line[0]=fixed[0]=1.;
  for(int t=1,v=root;t<T;t++,v=fwd[v][3]){
   int o=v/S;line[t]=line[t-1]*C0[o]/abs(C0[o]);fixed[t]=fixed[t-1]*link[v][3];
  }
  vector<double> data={resid,real(G[root][0])};
  int tmax=T/2+1;C u=link[root][2];
  vector<array<double,6>> curls(F);
  for(int x=0;x<F;x++){
   int k=0;for(int j=0;j<4;j++)for(int l=j+1;l<4;l++)curls[x][k++]=imag(loop(x,j,l));
  }
  for(auto ray:vector<pair<int,int>>{{0,0},{1,0},{1,1},{2,0},{2,2}}){
   auto [a,b]=ray;double kx=pi*a/L,ky=pi*b/L;vector<double> y(8*tmax);
   int cnt=0;
   set<pair<int,int>> star;
   for(int s:{-1,1})for(int z:{-1,1}){star.emplace(s*a,z*b);star.emplace(s*b,z*a);}
   for(auto [r,q]:star){
    kx=pi*r/L;ky=pi*q/L;cnt++;
    vector<C> z1(2*T),z2(2*T),shear(2*T);
    double ax=sin(kx/2),ay=sin(ky/2),mag=hypot(ax,ay);if(mag){ax/=mag;ay/=mag;}else ax=1;
    vector<C> X(2*L),Y(2*L);for(int j=0;j<2*L;j++){X[j]=cis(kx*j);Y[j]=cis(ky*j);}
    C mxy=cis((kx+ky)/2),mx=cis(kx/2),my=cis(ky/2);
    for(int x=0;x<F;x++){
     C e=X[p[x][0]]*Y[p[x][1]];int t=p[x][3];auto &c=curls[x];
     z1[t]+=e*mxy*c[0];z2[t]+=e*(ax*mx*c[1]+ay*my*c[3]);
     shear[t]+=e*(c[0]*(ax*c[1]+ay*c[3])+(-ay*c[2]+ax*c[4])*c[5]);
    }
    for(int l=0;l<tmax;l++)for(int t=0;t<2*T;t++){
     int v=(t+2*l)%(2*T);int j=l*8;
     y[j+5]+=real(conj(z1[t])*z1[v])/F;y[j+6]+=real(conj(z2[t])*z2[v])/F;y[j+7]+=real(conj(shear[t])*shear[v])/F;
    }
    for(int i=0;i<N;i++){
     int l=(i/S-root/S+T)%T;if(l>tmax-1)continue;
     int v=fwd[i][2];auto r0=G[i],r1=G[v];C w=link[i][2];int x=level[0][i];int o=level[0][root];
     C e=X[(p[x][0]-p[o][0]+2*L)%(2*L)]*Y[(p[x][1]-p[o][1]+2*L)%(2*L)];
     int j=8*l;double c=real(e);
     y[j]+=c*norm(r0[0]);
     y[j+1]+=c*real(conj(r0[0])*r0[1]*conj(u)+conj(r0[0])*r1[0]*w);
     y[j+2]+=c*2*real(conj(r0[0])*r1[1]*w*conj(u)+conj(r0[1])*r1[0]*w*u);
     y[j+3]+=real(e*line[l]*g[i]*conj(g[root])*r0[0]);
     // static string along positive x,y,z after temporal line
     int j0=root%S+(i/S)*S; C tr=fixed[l];
     for(int k=0;k<3;k++){
      int n=(p[x][k]-p[o][k]+2*L)%(2*L)/2;
      if(n<=L/2)while(n--){tr*=link[j0][k];j0=fwd[j0][k];}
      else for(int f=n;f<L;f++){j0=back[j0][k];tr*=conj(link[j0][k]);}
     }
     assert(j0==i);y[j+4]+=real(e*tr*r0[0]);
    }
   }
   for(auto s:y)data.push_back(s/cnt);
  }
  return data;
 }
};
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]);M b(L,T);FILE *f=fopen(argv[3],"rb");assert(f);int r=0;
 cout<<setprecision(11);
 while(fread(b.U.data(),sizeof(U4),b.F,f)==(size_t)b.F){
  if(argc>4 && r>=32)break; int origin=b.rng()%b.N;
  auto obs=b.measure(origin,argc>4);
  if(!r){
   auto save=b.U;vector<C>w(b.F);for(auto &x:w)x=cis(b.uni()*2*pi);
   for(int i=0;i<b.F;i++)for(int j=0;j<4;j++)b.U[i][j]*=w[i]*conj(w[b.up[i][j]]);
   auto ref=b.measure(origin,argc>4);double dev=0;
   for(int j=0;j<(int)obs.size();j++)dev=max(dev,abs(obs[j]-ref[j]));
   cerr<<L<<' '<<T<<" gauge max "<<dev<<'\n';assert(dev<1e-7);b.U=save;
  }
  cout<<r++;for(double x:obs)cout<<' '<<x;cout<<'\n';
 }
 fclose(f);
}
