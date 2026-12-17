#include "joint.h"
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]),hot=atoi(argv[3]),warm=atoi(argv[4]),n=atoi(argv[5]),stride=atoi(argv[6]);
 Box b(L,T);auto &U=b.U; auto &up=b.up;auto &dn=b.dn;int V=b.V;
 mt19937_64 gen(186123000+1000*L+10*T+hot);
 auto u=[&](){return (gen()>>11)*0x1p-53;};
 auto phase=[&](double r){return polar(1.,(u()-.5)*r);};
 normal_distribution<double> normal(0,1/sqrt(2*d));
 auto noise=[&](){double a=normal(gen),z=normal(gen);return C(a,z);};
 vector<C> s(V);
 for(int x=0;x<V;x++){
    for(C &r:U[x])r=hot?phase(2*pi):1.;
    s[x]=hot?noise():0.;
 }
 FILE *out=fopen(argv[7],"wb");assert(out);
 for(int it=-warm;it<n*stride;it++){
    bool reflect=it%2!=0;
    for(int x=0;x<V;x++){
        C a=0;
        for(int i=0;i<4;i++)a+=U[x][i]*s[up[x][i]]+conj(U[dn[x][i]][i])*s[dn[x][i]];
        C mean=(h/d)*a;
        s[x]=reflect?2.*mean-s[x]:mean+noise();
    }
    int accept=0;
    for(int x=0;x<V;x++)for(int i=0;i<4;i++){
        C a=coupling*b.corner(x,i)+2*h*s[x]*conj(s[up[x][i]]),r=U[x][i];
        if(it==-warm&&x<12){
            double old=0;for(int j=0;j<4;j++)if(i!=j)old+=real(b.loop(x,i,j)+b.loop(dn[x][j],i,j));
            assert(abs(real(conj(r)*b.corner(x,i))-old)<1e-10);
        }
        if(reflect){
            C z=norm(a)>1e-24?a*a*conj(r)/norm(a):r;
            assert(abs(real((z-r)*conj(a)))<1e-10);
            U[x][i]=z/abs(z);
        }else{
            C z=r*phase(u()<.04?2*pi:1.5);
            if(log(u())<real((z-r)*conj(a))){U[x][i]=z;accept++;}
        }
    }
    if(it<0||it%stride)continue;
    vector<array<double,16>> F(V);
    double pl=0,g=0,p=0,mm=0,flux[6]={};
    for(int x=0;x<V;x++){
        p+=norm(s[x]);int q=0;
        for(int i=0;i<4;i++){
            g+=real(conj(s[x])*U[x][i]*s[up[x][i]]);
            for(int j=i+1;j<4;j++){
                C z=b.loop(x,i,j);pl+=z.real();
                F[x][i*4+j]=arg(z);
                flux[q++]+=arg(z)*L*(j==3?T:L)/(2*pi*V);
            }
        }
    }
    for(int x=0;x<V;x++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++){
        auto D=[&](int i,int j,int k){return F[up[x][i]][4*j+k]-F[x][4*j+k];};
        double r=(D(i,j,k)-D(j,i,k)+D(k,i,j))/(2*pi);
        assert(abs(r-round(r))<1e-10);
        mm+=abs(round(r));
    }
    printf("%d %.9g %.11g %.11g %.11g %.11g %.11g",it,accept/(4.*V),pl/(6*V),p/V,g/(4*V),mm/(4*V),(d*p-2*h*g)/V);
    for(double r:flux)printf(" %.8g",r);printf("\n");
    assert(fwrite(U.data(),sizeof(U[0]),V,out)==V);
 }
 fclose(out);
}
