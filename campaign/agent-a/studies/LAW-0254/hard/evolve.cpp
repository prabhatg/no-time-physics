#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
inline double sq(double z){return z*z;}
extern "C" void calc(int n,double k0,double c,double cap,double t,double end,double* q,double* A,double* B,double* out,double* snap){
 int l=n*n*n,m=l*8;
 double r=n*k0/(2*M_PI),H=1500.*1500/(sqrt(3.)*2.435e18*10.7819495619);
 vector<int> nn(l*6);
 for(int i=0;i<l;i++)for(int j=0,h=n*n;j<3;j++,h/=n){
  int k=i/h%n;
  nn[6*i+2*j]=i+h*((k+1)%n-k);
  nn[6*i+2*j+1]=i+h*((k+n-1)%n-k);
 }
 vector<double> F(6*l),buf(m),K(12*m);
 double lost=0;
 auto rhs=[&](double* z,double* d){
  double work=0;
  for(int i=0;i<l;i++){
   int* w=&nn[6*i];
   double y=z[i],p=z[i+l],a=c*y*y*y,u=a*y/4;
   double lap=0,dot=0;
   for(int j=0;j<3;j++){
    double b=z[(2+j)*l+i],e=z[(5+j)*l+i]-u*b;
    F[j*l+i]=e;F[(3+j)*l+i]=u*e-b;
    lap+=(z[w[2*j]]-y)+(z[w[2*j+1]]-y);
    dot+=b*e;
   }
   d[i]=p;
   d[i+l]=r*r*lap+y*y*y*(1-sq(y*y))/4+a*dot-3*H*p;
   work+=96*H*p*p;
  }
  for(int j=0;j<6;j++){
   int a=(j+1)%3,b=(j+2)%3;
   double *X=&F[(3*(j/3)+a)*l],*Y=&F[(3*(j/3)+b)*l];
   for(int i=0;i<l;i++){
    int *w=&nn[6*i];
    d[(j+2)*l+i]=.5*r*((Y[w[2*a]]-Y[w[2*a+1]])-(X[w[2*b]]-X[w[2*b+1]]));
   }
  }
  return work/l;
 };
 double next=t,maxGauss=0,peak=0,err=0,E0=0,hit=-999;
 int step=0,cnt=0;
 while(true){
  double y=0,y2=0,p2=0,G=0,U=0,R=0,am=0,div=0,Y=0,P=0;
  for(int i=0;i<l;i++){
   int *w=&nn[6*i];
   y+=q[i];y2+=sq(q[i]);p2+=sq(q[i+l]);U+=sq(1-sq(sq(q[i])));
   Y=max(Y,abs(q[i]));P=max(P,abs(q[l+i]));
   double db=0,dd=0;
   for(int j=0;j<3;j++){
    G+=sq((q[w[2*j]]-q[i])*r);
    double *b=q+(2+j)*l,*d=b+3*l;
    R+=sq(b[i])+sq(d[i]-.25*c*sq(sq(q[i]))*b[i]);
    am+=sq(b[i])+sq(d[i]);
    db+=b[w[2*j]]-b[w[2*j+1]];
    dd+=d[w[2*j]]-d[w[2*j+1]];
   }
   div+=sq(db)+sq(dd);
  }
  y/=l;double sd=sqrt(max(0.,y2/l-y*y));
  U/=l;G*=16./l;p2*=16./l;R*=16./l;
  double E=U+G+p2+R;
  if(!step)E0=E;
  err=max(err,abs(E+lost-E0));peak=max(peak,R);maxGauss=max(maxGauss,.5*sqrt(div/am));
  if(t>0&&sd>.25*abs(y)&&hit==-999){hit=t;copy(q,q+m,snap);}
  if(t>=next||t>=end){
   double vals[]={t,y,sd,U,p2,G,R,E,lost,4*U-2*p2+2*G,peak,maxGauss,err,hit,double(step)};
   for(double x:vals)*out++=x;
   next=t+max(.35,t*.05);
   cnt++;
  }
  if(t>=end)break;
  double dt=min({cap/(.035+Y*Y+sqrt(P)),.12/r,1.,end-t});
  double heat=0;
  for(int i=0;i<12;i++){
   auto* k=K.data()+i*m;
   if(i==0){heat+=B[i]*rhs(q,k);continue;}
   copy(q,q+m,buf.begin());
   for(int j=0;j<i;j++){
    double a=A[12*i+j]*dt;
    if(a)for(int w=0;w<m;w++)buf[w]+=a*K[m*j+w];
   }
   heat+=B[i]*rhs(buf.data(),k);
  }
  for(int j=0;j<12;j++){
   double a=B[j]*dt;
   if(a)for(int w=0;w<m;w++)q[w]+=a*K[m*j+w];
  }
  lost+=heat*dt;
  step++;t+=dt;
 }
}
