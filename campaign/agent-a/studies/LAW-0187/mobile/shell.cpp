#define main originalmain
#include "measure.cpp"
#undef main
V plane(M& b,V r){
 V x(b.N),z(b.N),l=r;double rr=b.scalar(r,r);V init=r;
 for(int j=0;j<400&&rr>1e-20;j++){
  b.H(l,z);double step=rr/b.scalar(l,z);
  for(int i=0;i<b.N;i++){add(x[i],step,l[i]);add(r[i],-step,z[i]);}
  double q=b.scalar(r,r);for(int i=0;i<b.N;i++)for(int k=0;k<2;k++)l[i][k]=r[i][k]+(q/rr)*l[i][k];rr=q;
 }
 b.H(x,z);for(int i=0;i<b.N;i++)add(z[i],-1.,init[i]);assert(b.scalar(z,z)<1e-18);return x;
}
vector<double> shell(M&b,int root){
 int L=b.L,T=b.T,S=L*L*L;
 b.setup();double residual;auto g=b.dress(root,residual);vector<array<C,6>> w(b.N);
 vector<C>tem(T),line(T);
 for(int i=0;i<b.N;i++){
  int x=b.level[0][i];int u=b.p[x][0],v=b.p[x][1];
  int n[6]={0,u,-u,u+v,-u-v,v};
  for(int k=0;k<6;k++)w[i][k]=conj(g[i])*cis(pi*n[k]/L)/sqrt(S);
  tem[i/S]+=g[i]*b.link[i][3]*conj(g[b.fwd[i][3]]);
 }
 V r(b.N);vector<array<C,6>> a(T);
 for(int k=0;k<6;k+=2){
  for(int i=0;i<b.N;i++)if(i/S==root/S)r[i]={w[i][k],w[i][k+1]};
  auto q=plane(b,r);
  for(int i=0;i<b.N;i++)for(int j=0;j<2;j++)a[(i/S+T-root/S)%T][k+j]+=conj(w[i][k+j])*q[i][j];
 }
 vector<double> out;C z=1;
 for(int t=0;t<=T/2;t++){
  auto &q=a[t];
  double r[]={norm(q[0]),real(conj(q[0])*(q[1]+q[2]))*.5,real(conj(q[0])*(q[3]+q[4]))*.5,real(conj(q[2])*q[1]),real(conj(q[4])*q[3]),real(z*q[0]),real(z*(q[1]+q[2]))*.5,real(z*(q[3]+q[4]))*.5,real(conj(q[2])*q[5])};
  for(double x:r)out.push_back(x);
  int j=(t+root/S)%T;z*=tem[j]/abs(tem[j]);
 }
 return out;
}
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]);M b(L,T);
 auto f=fopen(argv[3],"rb");assert(f);cout<<setprecision(12);
 for(int j=-1;j<48;j++){
  if(j>=0)assert(fread(b.U.data(),sizeof(U4),b.F,f)==(size_t)b.F);
  auto x=shell(b,b.rng()%b.N);
  cout<<j;for(auto v:x)cout<<' '<<v;cout<<'\n';
 }
 fclose(f);
}
