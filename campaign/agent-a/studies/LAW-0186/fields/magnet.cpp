#include "joint.h"
#include "stars.h"
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]);
 Box g(L,T);auto M=modes(g);
 FILE *f=fopen(argv[3],"rb");assert(f);
 vector<Vec> B(g.V);
 while(fread(g.U.data(),sizeof(g.U[0]),g.V,f)==g.V){
    for(int x=0;x<g.V;x++)for(int i=0;i<3;i++)
       B[x][i]=imag(g.loop(x,(i+1)%3,(i+2)%3));
    vector<vector<double>> out(4,vector<double>(T/2+1));
    for(auto& k:M){
        vector<C> x(T),y(T);
        for(int t=0;t<T;t++){
            array<C,3>s={};
            for(int j=0;j<g.N;j++)for(int i=0;i<3;i++)s[i]+=B[t*g.N+j][i]*k.phase[j];
            for(int i=0;i<3;i++){
                x[t]+=k.center[i]*s[i]*k.a[i];y[t]+=k.center[i]*s[i]*k.b[i];
            }
        }
        for(int r=0;r<=T/2;r++)for(int t=0;t<T;t++){
            out[k.j*2][r]+=real(x[t]*conj(x[(t+r)%T]));
            out[k.j*2+1][r]+=real(y[t]*conj(y[(t+r)%T]));
        }
    }
    int j=0;
    for(auto &a:out){
        for(double u:a)printf("%.11g ",u/(g.V*(j<2?6.:24.)));
        j++;
    }
    printf("\n");
 }
 fclose(f);
}
