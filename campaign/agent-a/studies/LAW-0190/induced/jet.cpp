#include <complex>
using namespace std;
using Z=complex<double>;
struct J{
 Z a[5]{};
 J(double x=0){a[0]=x;}
};
J operator+(const J &x,const J &y){
 J t;for(int i=0;i<=4;i++)t.a[i]=x.a[i]+y.a[i];return t;
}
J operator*(const J &x,const J &y){
 J t;for(int i=0;i<=4;i++)for(int j=0;j+i<=4;j++)t.a[i+j]+=x.a[i]*y.a[j];return t;
}
J shift(double x,Z k){
 J r(cos(x/2));
 r.a[1]=-sin(x/2)*k*.5;
 for(int i=2;i<=4;i++)r.a[i]=-k*k*r.a[i-2]/(4.*i*(i-1));
 return r;
}
extern "C" void sumq(int n,double*p,double*w,double*out){
 double m2[]={.01,.0025,.000625,.00015625};
 long double sum[4]{};
 for(int j=0;j<n;j++)for(int k=0;k<n;k++){
   double y=cos(p[j]/2),u=cos(p[k]/2),A[4]={1,y,u,y*u};
   J r=shift(p[j],1.),s=shift(p[k],Z(0,1)),B[4]={1,r,s,r*s};
   J F[4]={1,.5*(r+y),.5*(s+u),(2.*r*s+r*u+s*y+2*y*u)*(1./6.)};
   J vert,ct;
   for(int a=0;a<4;a++){
     double mult=a==0?1.:(a==3?4.:2.);
     vert=vert+mult*F[a]*(B[a]+A[a]);
     ct=ct+mult*F[a]*F[a];
   }
   J den=(1+2.*r*r)*(1+2.*s*s);
   J v2=vert*vert;
   for(int l=0;l<n;l++)for(int i=0;i<n;i++){
     double P=cos(p[i]),W=(2+cos(p[l]))/27;
     double dt=-1.5*(2+P)*W/3;
     double vv=W*W*(1-P*P)/16;
     double ww=-.25*(1-P)*W*real(ct.a[4]);
     double wt=2*w[i]*w[j]*w[k]*w[l];
     for(int a=0;a<4;a++){
       double H=m2[a]+1.5+dt*real(den.a[0]);
       Z z[5];
       for(int b=0;b<5;b++){
         Z val=v2.a[b];
         for(int d=1;d<=b;d++)val-=den.a[d]*dt*z[b-d];
         z[b]=val/H;
       }
       sum[a]+=wt*(ww-vv*real(z[4]))/H;
     }
   }
 }
 for(int a=0;a<4;a++)out[a]=sum[a];
}
