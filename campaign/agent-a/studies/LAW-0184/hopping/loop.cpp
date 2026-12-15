#include <cmath>
#include <cstdio>
// Arguments are quadrature order, cos k, normalized weights on [0,pi],
// then a list of (m,h). Directions 0,1,2 have unit Wilson hopping.
int main(){
    int N;
    double x[128],w[128],m,h;
    if(scanf("%d",&N)!=1||N>128)return 1;
    for(int i=0;i<N;i++) if(scanf("%lf%lf",x+i,w+i)!=2)return 1;
    while(scanf("%lf%lf",&m,&h)==2){
        double A=0,B=0,Z=0,Y=0;
        // exploit the exchange 1<->2? Keep the raw tensor product instead.
        for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){
            const double a=x[i],b=x[j],c=x[k],s=3-a-b-c;
            const double mass=m+s, Kin=3-a*a-b*b-c*c;
            const double P=w[i]*w[j]*w[k];
            double aa=0,bb=0,zz=0,yy=0;
            for(int l=0;l<N;l++){
                const double z=x[l],M=mass+h*(1-z),D=M*M+Kin+h*h*(1-z*z),d=1/D;
                const double d0=M+a,d1=M+b,dz=M+h*z;
                const double p0=1-a*a,p1=1-b*b,pz=1-z*z;
                const double r=2*d0*d1*d-1,t=2*d0*dz*d-1;
                aa+=w[l]*(2-4*p0*p1*r*r)*d*d;
                bb+=w[l]*h*h*(2-4*p0*pz*t*t)*d*d;
                const double sum=3+h*h;
                auto wave=[&](double v,double y,double f){
                    double slope=2*v*f*y+v*v*(y-1)-sum*y;
                    double cross=2*v*f*(1-y*y)*(v*(f+v)-sum);
                    return (cross*d-slope)*d;
                };
                zz+=w[l]*(wave(h,z,dz)-wave(1,a,d0))/(2*(s+1-z));
                yy+=w[l]*m*m*d*((z-a)-2*d*(h*dz*pz-d0*p0))/(4*(s+1-z)*(s+1-z));
            }
            A+=P*aa;B+=P*bb;Z+=P*zz;Y+=P*yy;
        }
        printf("%.14g %.14g %.14g %.14g\n",A,B,Z,Y);
    }
}
