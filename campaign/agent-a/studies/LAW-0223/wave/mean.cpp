// Numerical Riemann bounds on the analytic recurrence. No floating-point enclosure.
#include <iostream>
#include <cmath>
#include <vector>
#include <iomanip>
#include <algorithm>
using namespace std;
int main(){
    const double pi=acos(-1.);
    cout<<setprecision(9);
    for(int m: {96,256}) {
        int n=6*m;
        vector<double> x(n+1);
        for(int i=0;i<=n;i++)x[i]=2*pow(sinh(i/(2.*m)),2);
        for(double q: {100.,400.,1600.}){
            double a=2*sqrt(q/6);
            vector<double> f(n+1),lo(n),hi(n);
            for(int i=0;i<=n;i++)f[i]=exp(-q*4*pi/3*(log1p(x[i]/2)-x[i]/(2+x[i])));
            for(int k=0;k<n;k++){
                double l=0,h=0,twoL=0,twoH=0,self=0;
                double wL=a*.5/(2+x[k+1]),wH=a*.5/(2+x[k]);
                double t=x[k],T=x[k+1];
                // Chord bins i,j. At fixed k the shape increases with T, decreases with i,j.
                for(int i=0;i<=k && f[i]>0;i++){
                    double cL=wL*f[i+1]*2*(x[i+1]-x[i]), cH=wH*f[i]*2*(x[i+1]-x[i]);
                    for(int j=0;j<=k-i;j++){
                        double dB=2*(x[j+1]-x[j]);
                        if(i+j+2<k){
                            double e=x[i+1],g=x[j+1];
                            double z=t-e-g;
                            double b=cL*dB*sqrt(max(0.,z*z-2*(t+2)*e*g))/t;
                            l+=b*lo[j];
                            twoL+=b*a*f[j+1];
                        }
                        double e=x[i],g=x[j];
                        double z=T-e-g;
                        double b=cH*dB*sqrt(max(0.,z*z-2*(T+2)*e*g))/T;
                        if(j==k)self+=b;
                        else h+=b*hi[j];
                        twoH+=b*a*f[j];
                    }
                }
                if(self>=1)return 2;
                lo[k]=a*f[k+1]+l;
                hi[k]=(a*f[k]+h)/(1-self);
                if(k==m-1||k==3*m-1||k==6*m-1)
                    cout<<m<<" "<<int(q)<<" "<<(k+1)/m<<" "<<lo[k]<<" "<<hi[k]<<" "<<twoL<<" "<<twoH<<" "<<lo[k]+twoL<<" "<<hi[k]+twoH<<endl;
            }
        }
    }
}
