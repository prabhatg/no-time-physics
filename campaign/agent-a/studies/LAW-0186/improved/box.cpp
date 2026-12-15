#include <bits/stdc++.h>
using namespace std;
using C=complex<double>;
using V=vector<C>; using R=vector<double>;
constexpr double pi=3.141592653589793,h=.25,m2=.01;
C phase(double x){return {cos(x),sin(x)};}
struct Box{
 int L,T,N;double beta;mt19937_64 rng;normal_distribution<double> g;
 vector<int> a[4],b[4];V phi,U,grad,P[16];R th,d,s,c;double twist[6],stiff[6],sg,sp,wil;
 Box(int l,int t,double be,int seed):L(l),T(t),N(l*l*l*t),beta(be),rng(seed){
  int step=1;
  for(int j=0;j<4;j++){
   int n=j==3?T:L;
   for(int i=0;i<N;i++){
    a[j].push_back(i+step-(i/step%n==n-1?step*n:0));b[j].push_back(i-step+(i/step%n==0?step*n:0));
   }step*=n;
  }
  phi.resize(N);grad.resize(N);U.resize(4*N);th.resize(4*N);d.resize(4*N);s.resize(N);c.resize(N);
  for(auto&v:P)v.resize(N);
 }
 double mix(int i,const R&f,int j,int k){
  int y=a[j][i],z=b[j][i];
  return -.25*f[i]+(f[y]+f[z]+f[a[k][i]]+f[b[k][i]])/24+
   (f[a[k][y]]+f[a[k][z]]+f[b[k][y]]+f[b[k][z]])/48;
 }
 // average covariant shifts over all permutations of each subset
 void scalar(const V&v){
  P[0]=v;
  for(int l=1;l<16;l++){
   int k=__builtin_popcount(l);
   fill(P[l].begin(),P[l].end(),0.);
   for(int j=0;j<4;j++)if(l>>j&1){
    auto &x=P[l^(1<<j)];auto *u=U.data()+j*N;
    for(int i=0;i<N;i++){
     int y=b[j][i];
     P[l][i]+=(4.*x[i]+u[i]*x[a[j][i]]+conj(u[y])*x[y])/(6*k+0.);
    }
   }
  }
 }
 double eval(bool meas=false){
  sg=sp=wil=0;fill(d.begin(),d.end(),0.);
  for(int i=0;i<4*N;i++)U[i]=phase(th[i]);
  int f=0;
  for(int j=0;j<4;j++)for(int k=j+1;k<4;k++,f++){
   int r=0;while(r==j||r==k)r++;
   int q=6-j-k-r;
   for(int i=0;i<N;i++){
    double x=th[j*N+i]+th[k*N+a[j][i]]-th[j*N+a[k][i]]-th[k*N+i];
    s[i]=sin(x);c[i]=cos(x);wil+=c[i];
   }
   twist[f]=stiff[f]=0;
   for(int i=0;i<N;i++){
    double y=mix(i,s,r,q),z=beta*(s[i]+c[i]*y);
    sg+=1-c[i]+.5*s[i]*y;
    if(meas){twist[f]+=z;stiff[f]+=beta*(c[i]-s[i]*y+c[i]*mix(i,c,r,q));}
    d[j*N+i]+=z;d[k*N+a[j][i]]+=z;d[j*N+a[k][i]]-=z;d[k*N+i]-=z;
   }
  }
  scalar(phi);
  for(int i=0;i<N;i++){
   grad[i]=2.*((m2+6*h)*phi[i]-6*h*P[15][i]);
   sp+=.5*real(conj(phi[i])*grad[i]);
  }
  for(int j=0;j<4;j++){
   int rem=15^(1<<j);
   for(int l=0;l<16;l++)if(!(l>>j&1)){
    double coeff=h/(l==0||l==rem?2:6);
    for(int i=0;i<N;i++)d[j*N+i]+=coeff*imag(conj(P[l][i])*U[j*N+i]*P[rem^l][a[j][i]]);
   }
  }
  return beta*sg+sp;
 }
 double uni(){return generate_canonical<double,53>(rng);}
 int hmc(double dt,int steps){
  V orig=phi,v(N);R old=th,p(4*N);
  for(C& x:v)x={g(rng),g(rng)};
  for(auto& x:p)x=g(rng);
  auto energy=[&](){double z=0;for(auto x:v)z+=norm(x);for(auto x:p)z+=x*x;return .5*z+sp+beta*sg;};
  auto kick=[&](double t){for(int i=0;i<N;i++)v[i]-=t*grad[i];for(int i=0;i<4*N;i++)p[i]-=t*d[i];};
  double e=energy();
  kick(dt*.5);
  for(int j=0;j<steps;j++){
   for(int i=0;i<N;i++)phi[i]+=dt*v[i];
   for(int i=0;i<4*N;i++)th[i]+=dt*p[i];
   eval();kick(dt*(j+1==steps?.5:1));
  }
  if(log(uni())<e-energy())return 1;
  phi=orig;th=old;eval();return 0;
 }
 void test(){
  for(C& x:phi)x={g(rng),g(rng)};
  for(auto& x:th)x=g(rng);
  double action=eval(),err=0;
  auto der=[&](double &x,double exact){double v=x;x=v+.00001;double r=eval();x=v-.00001;double l=eval();x=v;eval();err=max(err,abs((r-l)/.00002-exact));};
  err=0;
  for(int i=0;i<16;i++){int n=rng()%d.size();der(th[n],d[n]);n%=N;
   der(reinterpret_cast<double*>(&phi[n])[i%2],i%2?grad[n].imag():grad[n].real());}
  R w(N);for(auto& x:w)x=g(rng);
  for(int i=0;i<N;i++){phi[i]*=phase(w[i]);for(int j=0;j<4;j++)th[j*N+i]+=w[i]-w[a[j][i]];}
  double gauge=abs(action-eval());
  fill(th.begin(),th.end(),0.);
  for(int i=0;i<N;i++)phi[i]=phase(2*pi*((i%L+2*(i/L%L)+i/L/L%L)*1./L+(i/L/L/L)*1./T));
  eval();double target=m2+6*h*(1-pow((2+cos(2*pi/L))/3,2)*(2+cos(4*pi/L))/3*(2+cos(2*pi/T))/3);
  assert(gauge<1e-8&&err<2e-6&&abs(sp/N-target)<1e-10);
  cout<<"force <2e-6, Ward <1e-8, free <1e-10\n";
 }
 void obs(){
  eval(true);
  double density=0;for(auto x:phi)density+=norm(x);
  cout<<' '<<sg/N<<' '<<sp/N<<' '<<density/N<<' '<<wil/(6*N);
  for(int i=0;i<6;i++)cout<<' '<<twist[i]/sqrt(N)<<' '<<stiff[i]/N;
  // Static unit line at slice origin compensates the scalar. Spatial shortest tree x then y then z.
  int K=L*L*L;
  V tree(N,1.);
  for(int i=0;i<N;i++)if(i%K){
   int j=i/L/L%L?2:i/L%L?1:0;
   int u=b[j][i];tree[i]=tree[u]*U[j*N+u];
  }
  for(int ray=0;ray<3;ray++){
   vector<V> amp(3,V(T));
   double k=2*pi/L,ky=ray?k:0;
   for(int i=0;i<N;i++){
    C e=phase(k*(i%L)*(ray!=0)+ky*(i/L%L)*(ray==2));
    int t=i/K;
    amp[0][t]+=e*tree[i]*phi[i];
    for(int r=0;r<2;r++){
     int j=0,l=1+r;
     auto f=[&](int o,int p){return imag(U[o*N+i]*U[p*N+a[o][i]]*conj(U[o*N+a[p][i]]*U[p*N+i]));};
     C field=f(j,l)*phase((ray?k:0)*.5+(l==1&&ray==2?ky*.5:0));
     if(r==1&&ray==2)field=(field+f(1,2)*phase(.5*ky))/sqrt(2.);
     amp[1+r][t]+=e*field;
    }
   }
   for(int r=0;r<(ray?3:1);r++)for(int lag=0;lag<=4;lag++){
    double z=0;
    for(int t=0;t<T;t++){
     C u=1.;if(!r)for(int v=0;v<lag;v++)u*=U[3*N+((t+v)%T)*K];
     z+=real(conj(amp[r][t])*u*amp[r][(t+lag)%T]);
    }
    cout<<' '<<z/N;
   }
  }
  cout<<'\n';
 }
};
int main(int argc,char**argv){
 if(argc==1){Box(4,6,2,186).test();return 0;}
 int L=atoi(argv[1]),T=atoi(argv[2]),be=atoi(argv[3]),hot=atoi(argv[4]),n=atoi(argv[5]);Box v(L,T,be,186000+L*100+2*be+hot+T*10000);
 if(hot)for(auto& x:v.th)x=2*pi*v.uni()-pi;
 double dt=.026*pow(8./L,.75)/sqrt(be);v.eval();
 for(int i=-200;i<n;i++){
  int j=4+(v.rng()%5);
  int ok=v.hmc(dt,j);
  if(i>= -152&&i< -52)dt*=exp((ok-.77)*.054);
  if(i>=0){cout<<setprecision(9)<<L<<' '<<T<<' '<<be<<' '<<hot<<' '<<i<<' '<<dt<<' '<<ok;v.obs();}
 }
}
