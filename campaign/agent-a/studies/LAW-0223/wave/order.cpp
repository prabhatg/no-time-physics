// Points in order of increasing conformal lookback from receiver (index 0).
#include <cmath>
#include <cstdint>
#include <vector>
#include <complex>
#include <algorithm>
using U = uint64_t;
using C = std::complex<double>;
struct X { double t,x,y,z; };
static bool future(X a,X b){
    const double t=a.t-b.t, x=a.x-b.x,y=a.y-b.y,z=a.z-b.z;
    return t>0 && x*x+y*y+z*z<t*t;
}
static X read(const double *p){return {p[0],p[1],p[2],p[3]};}
extern "C" int count(const double *data,int n){
    std::vector<X> near;
    for(int i=0;i<n;i++){
        X a=read(data+4*i);
        bool free=true;
        for(X b:near)if(future(a,b)){free=false;break;}
        if(free)near.push_back(a);
    }
    return int(near.size());
}
extern "C" void propagate(const double *data,int n,const double *c,double *out){
    std::vector<X> x;
    for(int i=0;i<n;i++)x.push_back(read(data+4*i));
    const int width=(n+63)/64;
    std::vector<U> history(n*width,0);
    std::vector<C> amp(n);
    std::vector<double> scalar(n*5);
    std::vector<int> dist1(n,0);
    int edges=0,k=0;
    std::vector<double> alt(n),count2(n),count3(n);
    double k4=0;
    for(int i=1;i<n;i++){
        U *row=history.data()+width*i;
        double *s=scalar.data()+i*5;
        double acc[5]={}; C z=0;
        for(int h=(i-1)/64;h>=0;h--){
            if(row[h]==~U(0))continue;
            U bits=0;
            const int n0=64*h,m=std::min(i-n0,64);
            for(int j=0;j<m;j++)
                bits|=U(future(x[i],x[n0+j]))<<j;
            while((bits&~row[h])!=0){
                const int b=63-__builtin_clzll(bits&~row[h]);
                const int j=n0+b;
                const U *r=history.data()+width*j;
                for(int a=0;a<=h;a++)row[a]|=r[a];
                row[h]|=U(1)<<b;
                edges++;
                if(!j)dist1[i]=1;
                if(i==n-1){k+=dist1[j];k4+=count3[j];}
                count2[i]+=dist1[j]; count3[i]+=count2[j];
                alt[i]+=!j?1:c[5]*alt[j];
                for(int l=0;l<5;l++)acc[l]+=!j?1:c[l]*scalar[5*j+l];
                double p=(x[i].x*x[j].y-x[i].y*x[j].x)/2;
                z+=std::polar(1.,p)*(!j?C(1):c[1]*amp[j]);
            }
        }
        for(int l=0;l<5;l++)s[l]=acc[l];
        amp[i]=z;
    }
    for(int l=0;l<5;l++)out[l]=scalar[(n-1)*5+l];
    out[5]=amp.back().real();out[6]=amp.back().imag();
    out[7]=k;out[8]=edges;out[9]=dist1.back();out[10]=alt.back();out[11]=count3.back();out[12]=k4;
}
