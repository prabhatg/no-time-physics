#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
constexpr double G=1500.,M=2.435e18,mi=10.7819495619,v0=1180484.28888;
const double H=G*G/(sqrt(3.)*M*mi),gamma0=mi*mi/(64*M_PI*v0*v0);
inline double sq(double y){return y*y;}
struct Box {
 int n,m,L,d;double h,c1,c2;
 vector<int> shift;
 Box(int N,double dx,int order):n(N),m(N/2),L(n*n*n),d(n*n),h(dx),shift(4*N){
   c1=(order==4?4./3.:1.)/sq(h);c2=(order==4?-1./12.:0.)/sq(h);
   for(int x=0;x<n;x++)for(int r=0;r<4;r++){
    int u=x+(1+r/2)*(r%2?-1:1);
    if(u<0)u=-1-u;
    if(u>=n)u=2*n-1-u;
    shift[4*x+r]=u-x;
   }
 }
 double step(double* y,double *p,double* a,int R){
  double out=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
   int x=i*d+j*n;int *s=&shift[i*4],*t=&shift[j*4];
   for(int k=0;k<n;k++){
    int l=x+k;const double *u=y+l;double b=*u;int *v=&shift[k*4];
    double near=(u[s[0]*d]+u[s[1]*d])+(u[t[0]*n]+u[t[1]*n])+(u[v[0]]+u[v[1]])-6*b;
    double far=(u[s[2]*d]+u[s[3]*d])+(u[t[2]*n]+u[t[3]*n])+(u[v[2]]+u[v[3]])-6*b;
    double w=b*b*b;
    a[l]=c1*near+c2*far+.25*w*(1-w*b)-(3*H+gamma0*w*w)*p[l];
   }
  }
  if(R<0)return 0;
  for(int i=-R;i<=R;i++)for(int j=-R;j<=R;j++)for(int k=-R;k<=R;k++){
    int l=(i+m)*d+(j+m)*n+k+m;
    double sum=0;
    int pos[]={i,j,k};int stride[]={d,n,1};
    for(int t=0;t<3;t++)for(int r:{1,-1,2,-2})if(abs(pos[t]+r)>R){
      int b=l+r*stride[t];sum+=(abs(r)==1?c1:c2)*(p[l]+p[b])*(y[b]-y[l]);
    }
    out+=16*sum-32*(3*H+gamma0*sq(y[l]*y[l]*y[l]))*sq(p[l]);
  }
  return out/pow(2*R+1,3);
 }
 void read(double *y,double *p,double time,double work,int R,double *log){
  double E=0,K=0,U=0,D=0,Q=0,peak=-100,sh=0;int where=0;
  for(int i=-R;i<=R;i++)for(int j=-R;j<=R;j++)for(int k=-R;k<=R;k++){
   int l=(i+m)*d+(j+m)*n+k+m;
   double g2=0;
   for(int r:{d,n,1}){
    D+=8*(c1*(sq(y[l+r]-y[l])+sq(y[l-r]-y[l]))+c2*(sq(y[l+2*r]-y[l])+sq(y[l-2*r]-y[l])));
    g2+=sq((y[l+r]-y[l-r])/(2*h));
   }
   sh+=32*sqrt(2./3.)*g2;
   Q+=32*gamma0*sq(y[l]*y[l]*y[l]*p[l]);
   U+=sq(1-sq(sq(y[l])));K+=16*sq(p[l]);
  }
  for(int i=-m/2;i<=m/2;i++)for(int j=-m/2;j<=m/2;j++)for(int k=-m/2;k<=m/2;k++){
   int l=(i+m)*d+(j+m)*n+k+m;
   if(y[l]>peak){peak=y[l];where=l;}
  }
  double s=pow(2*R+1,3);U/=s;K/=s;D/=s;
  E=K+U+D;
  int l=m*(1+n+d);double z=y[l],v=p[l],lap=0,gr=0;
  for(int r:{d,n,1}){
    lap+=c1*(y[l+r]+y[l-r]-2*z)+c2*(y[l+2*r]+y[l-2*r]-2*z);
    gr+=sq((y[l+r]-y[l-r])/(2*h));
  }
  double vals[]={time,z,v,lap,gr,16*v*v+sq(1-sq(sq(z))),peak,(where/d-m)*h,(where/n%n-m)*h,(where%n-m)*h,K,U,D,E,work,sh/s,Q/s};
  copy(vals,vals+17,log);
 }
};
extern "C" int follow(double *z,int n,double dx,double time,double stop,double target,double dt,int order,int R,double* log){
 Box b(n,dx,order);int L=b.L;double* p=z+L;
 vector<double> a(L),u(L),v(L),y1(L),p1(L);
 double work=0;
 for(int s=0;s<5000;s++){
  if(R>=0)b.read(z,p,time,work,R,log+s*17);
  double peak=*max_element(z,z+L);
  if(time>=stop||peak>=target){log[s*17]=time;log[s*17+1]=R>=0?log[s*17+1]:peak;return s+1;}
  double h=min(dt,stop-time);
  for(int r=0;r<4;r++){
   auto y=r?u.data():z;auto w=r?v.data():p;
   double alpha=h*(r==0||r==3?1.:2.)/6,fac=r==2?h:.5*h;
   work+=alpha*b.step(y,w,a.data(),R);
   for(int i=0;i<L;i++){
     double vel=w[i];
     y1[i]=(r==0?z[i]:y1[i])+alpha*vel;
     p1[i]=(r==0?p[i]:p1[i])+alpha*a[i];
     u[i]=z[i]+fac*vel;v[i]=p[i]+fac*a[i];
   }
  }
  copy(y1.begin(),y1.end(),z);copy(p1.begin(),p1.end(),p);time+=h;
 }
 return -1;
}
