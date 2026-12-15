#include <cmath>
#include <array>
using namespace std;
struct Path {
   // Three mask bits y,t,z. Indices A record bits still at centers during x-step (after).
   // Fields X,Y here omit time. C = cos(k_t/2), D=cos((k_t+q_t)/2).
   double W[8][8][4]{}; // basis 1,C²,D²,CD
   double T[8][2]{}; // basis 1,C²
   double V[8][4]{};
   Path(double kh, double lh, double z) {
     double X[8],Y[8]; int fact[]={1,1,2,6,24};
     for (int a=0;a<8;a++) {
       X[a]=(a&1?kh:1)*(a&4?z:1);
       Y[a]=(a&1?lh:1)*(a&4?z:1);
     }
     for (int s=0;s<8;s++) {
       int n=__builtin_popcount(s);
       double w=3./81*(1<<n),p[8];
       for (int a=s;;a=(a-1)&s) {
         int b=__builtin_popcount(a);
         p[a]=double(fact[b]*fact[n-b])/fact[n+1];
         double u=X[a]*Y[s^a]*Y[s],v=Y[a]*X[s^a]*X[s];
         if (!(s&2)) V[a][0]+=w*p[a]*(u+v);
         else if(a&2) V[a][3]+=w*p[a]*(u+v);
         else { V[a][2]+=w*p[a]*u; V[a][1]+=w*p[a]*v; }
         T[a][bool(s&2)]+=w*p[a]*X[s]*X[s];
         if (!a) break;
       }
       for (int a=s;;a=(a-1)&s) {
          for (int b=s;;b=(b-1)&s) {
             int i=!(s&2)?0: ((a^b)&2?3:((a&2)?1:2));
             if (a<=b) W[a][b][i]+=w*p[a]*p[b]*X[a]*Y[s^a]*X[b]*Y[s^b];
             if (!b) break;
          }
          if (!a)break;
       }
     }
   }
};
struct Prop {
   double d,R,C,a,E;
   Prop(double B,double m){
      d=2/B;
      double t=(m*m+1.5*(1-B))/B;
      C=1+2*t; E=2*asinh(sqrt(t)); a=exp(-E); R=d/(2*sqrt(t*(1+t)));
   }
};
// p = axial, list h = cos(q_t/2). h=cosh(ω/2) below threshold.
extern "C" void response(int n,double *k,double *wt,double m,double p,int d,double *h,double *out,int mode) {
   for(int j=0;j<n;j++) for(int sign:{-1,1}) for(int r=0;r<n;r++) {
      double y=sign*k[j]-p/2, z=k[r];
      Path t(cos(y/2),cos((y+p)/2),cos(z/2));
      double B=(2+cos(z))/27,F=B*(2+cos(y)),G=B*(2+cos(y+p));
      for(int i=0;i<n;i++){
         double c=cos(k[i]),v2=(1-c*c)/16,cos2=(1+c)/2,sin2=(1-c)/2;
         double weight=wt[j]*wt[r]*wt[i]; // 2 flavors times half weight from ±y
         Prop u((2+c)*F,m),v((2+c)*G,m);
         double s=sinh(u.E+v.E), l=sinh((u.E+v.E)/2); l=2*l*l;
         for(int f=0;f<d;f++){
           double h0=h[f],q=2*h0*h0-1; // cos qt
           double D=u.R*v.R*s/(l+(1-q));
           double tx=(1+u.a)/2,ty=(1+q*u.a)/2,txy=tx*h0;
           // Coefficients for the vertex V in basis 1,1/Gu,1/Gv.
           double r0[8],r1[8],r2[8],g0[8],g1[8],g2[8];
           for (int a=0;a<8;a++) {
             const double *b=t.V[a];
             double x=(b[1]+b[3]/(2*h0))/2,y1=(b[2]+b[3]/(2*h0))/2;
             r0[a]=b[0]+b[3]*(h0*h0-1)/(2*h0)+(1+u.C)*x+(1+v.C)*y1;
             r1[a]=-x*u.d;r2[a]=-y1*v.d;
             g0[a]=D*r0[a]+v.R*r1[a]+u.R*r2[a];
             g1[a]=v.R*(r0[a]+(u.C-q*v.a)/u.d*r1[a])+r2[a];
             g2[a]=u.R*(r0[a]+(v.C-q*u.a)/v.d*r2[a])+r1[a];
           }
           for (int a=0;a<8;a++)for(int b=a;b<8;b++) {
             const double *w=t.W[a][b];
             double ct=0;
             if (a==b)ct=cos2*(t.T[a][0]+tx*t.T[a][1]);
             ct-=sin2*(w[0]+w[1]*tx+w[2]*ty+w[3]*txy);
             double ex=v2*(g0[a]*r0[b]+g1[a]*r1[b]+g2[a]*r2[b]);
             out[64*f+a*8+b]+=weight*((mode==1?0:.5*ct*u.R)-(mode==2?0:ex));
           }
         }
      }
   }
}
