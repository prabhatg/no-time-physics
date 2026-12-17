#include "joint.h"
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]);Box g(L,T);
 FILE *f=fopen(argv[3],"rb");assert(f);
 vector<array<C,4>> P(g.V);
 while(fread(g.U.data(),sizeof(g.U[0]),g.V,f)==g.V){
    double w[4][4]={};
    for(int i=0;i<3;i++){
       double f=0;
       for(int x=0;x<g.V;x++)f+=arg(g.loop(x,i,3));
       double unit=2*pi/(L*T);
       C erase=polar(1.,-unit*round(f/(unit*g.V)));
       for(int x=0;x<g.V;x++){
          C z=1;
          for(int a=0,y=x;a<4;a++,y=g.up[y][i]){
             z*=erase*g.loop(y,i,3);P[x][a]=z;
          }
       }
       for(int x=0;x<g.V;x++){
          for(int a=0;a<4;a++){
             C z=1;
             for(int b=0,y=x;b<4;b++,y=g.up[y][3]){
                z*=P[y][a];w[a][b]+=z.real();
             }
          }
       }
    }
    for(auto &r:w)for(double z:r)printf("%.11g ",z/(3*g.V));
    printf("\n");
 }
 fclose(f);
}
