#define main unused_meter_entry
#include "../base/measure.cpp"
#undef main

void read_clock(M &b, int root){
  b.setup();
  auto G=b.solve(root);
  int L=b.L,T=b.T,S=L*L*L;
  double c[2][2][16]={};
  for(int i=0;i<b.N;i++){
    int t=(i/S-root/S+T)%T;
    double p=4*pi*(i%L-root%L)/L;
    for(int sign:{-1,1}){
      C u=1.;
      int y=i;
      for(int j=0;j<L;j++){
        double r=.5*real(conj(G[i][0])*u*G[y][0]);
        for(int a=0;a<2;a++)for(int f=0;f<2;f++)
          c[a][f][t]+=r*cos(p*a)*cos(2*pi*j*f/L);
        if(sign==1){u*=b.link[y][1];y=b.fwd[y][1];}
        else{y=b.back[y][1];u*=conj(b.link[y][1]);}
      }
    }
  }
  for(auto &r:c)for(auto &z:r)for(int h=0;h<T;h++)cout<<z[h]<<' ';
  cout<<'\n';
}

void fluxes(M &b, ofstream& out){
  int n=b.L*b.L*b.L;
  // Positive face normal i through the far face of each coarse cell.
  for(int x=0;x<n;x++)for(int i=0;i<3;i++){
    int j=(i+1)%3,k=(i+2)%3;
    int y=b.fwd[x][i];
    C w=b.link[y][j]*b.link[b.fwd[y][j]][k]*conj(b.link[b.fwd[y][k]][j]*b.link[y][k]);
    out<<arg(w)<<' ';
  }
  out<<'\n';
}
int main(int argc,char**argv){
 M b(6,atoi(argv[4]));
 cout<<setprecision(15);
 ofstream out(argv[3]);out<<setprecision(17);
 read_clock(b,17);
 for(int start=0;start<2;start++){
   auto f=fopen(argv[start+1],"rb");assert(f);
   for(int j=0;j<32;j++){
     assert(fread(b.U.data(),sizeof(U4),b.F,f)==(size_t)b.F);
     read_clock(b,b.rng()%b.N);
     if(j<4)fluxes(b,out);
   }
   fclose(f);
 }
}
