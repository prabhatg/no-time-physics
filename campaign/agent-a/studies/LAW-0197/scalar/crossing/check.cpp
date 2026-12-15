// Build every edge independently by removing a photon from the upper sector.
// All products after witness decoding use integer arithmetic.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using I=long long;using Z=__int128;
int C,J,extra,base,parity,K;
I w[8],b[8],d[2],amp[8][8][64];
I read1(){I a;assert(cin.read((char*)&a,8));return a;}
int ex(int i){return i>=64?1:i/8%2;}
I countAll(){
 I res=0;
 for(int t=0;t<=2*extra;t++){
  int count[5]={base!=0,0,base==2,0,0};
  if(t){count[2*t-2]++;count[2*t-1]++;}
  // count all occupations by building the generating function species by species
  I ways[6][8]={};ways[0][0]=1;
  for(int j=0;j<5;j++){
   int mx=j==4?C:count[j];I u[6][6][8]={};
   memcpy(u[0],ways,sizeof(ways));
   for(int l=0;l<(j==4?8:16);l++){
    int step=ex(j*16+l);
    for(int n=1;n<=mx;n++)for(int x=step;x<=C;x++)for(int p=0;p<8;p++)
     u[n][x][(p+l)%8]+=u[n-1][x-step][p];
   }
   if(j==4){
    for(int n=0;n<=mx;n++)for(int x=parity;x<=C;x+=2)res+=u[n][x][K];
   }else memcpy(ways,u[mx],sizeof(ways));
  }
 }
 return res;
}
void check(){
 for(I i:{C,J,extra,base,parity,K})assert(i==read1());
 I n=read1(),E=read1();
 assert(n==countAll()&&n<4000000&&abs(E)<20LL*10000000000LL);
 vector<U> id(n);vector<Z> a(n),sum(n),slack(n);
 unordered_map<U,int> where;
 where.reserve(n);
 for(int i=0;i<n;i++){
  U y=id[i]=read1();assert(where.emplace(y,i).second);
  int x=0,p=0,last=72,m[5]={};
  while(y){int j=y%128-1;y/=128;assert(j>=0&&j<72&&j<=last);last=j;
   x+=ex(j);p+=j%8;m[j/16]++;}
  assert(x%2==parity&&x<=C&&p%8==K&&m[0]-m[1]==(base>0)&&m[2]-m[3]==(base==2)&&m[1]+m[3]<=extra);
 }
 for(auto&y:a){double r;assert(cin.read((char*)&r,8)&&r>0&&r<=1);y=Z(r*1e20);assert(y>0);}
 for(int s=0;s<n;s++){
  int m[72]={},matter=0,x=0,p=0;I energy=0;
  for(U z=id[s];z;z/=128){int j=z%128-1;m[j]++;x+=ex(j);energy+=w[j%8];if(j<64){matter++;energy+=d[ex(j)];}}
  sum[s]+=Z(10000)*(energy-E)*a[s];
  auto edge=[&](int i,int j,int r){
   assert(r>0&&r<64);
   U key=0;for(int u=0;u<72;u++)for(int h=0;h<m[u];h++)key=key*128+u+1;
   int t=where.at(key);I f=amp[i%8][j%8][r];
   sum[s]-=Z(f)*a[t];sum[t]-=Z(f)*a[s];
   slack[s]+=a[t];slack[t]+=a[s];
  };
  for(int q=0;q<8;q++)if(m[64+q]){
   int occ=m[64+q]--;
   for(int i=0;i<64;i++)if(m[i]){
    int j=i/16*16+(1-ex(i))*8+(i+q)%8;
    int r=occ*m[i]--*(++m[j]);edge(i,j,r);m[i]++;m[j]--;
    if(i/16%2==0){
     int k=i/16*16+16+(1-ex(i))*8+(16-i%8-q)%8;
     if(m[k]){
      int r=occ*m[i]--*m[k]--;edge(i,k,r);m[i]++;m[k]++;
     }
    }
   }
   if(extra&&matter==base)for(int i=0;i<64;i++)if(i/16%2==0){
    int k=i/16*16+16+(1-ex(i))*8+(8+q-i%8)%8;
    int r=occ*(++m[i])*(++m[k]);edge(i,k,r);m[i]--;m[k]--;
   }
   m[64+q]++;
  }
 }
 I err=0;
 for(int s=0;s<n;s++){
  Z y=(sum[s]<0?-sum[s]:sum[s])+slack[s];
  Z div=10000*a[s];assert(y<div*10000000000LL);
  err=max(err,I((y+div-1)/div));
 }
 // Widen to fixed bands for reproducibility.
 const I step=100000;
 I lo=((E-err+20LL*10000000000LL)/step-1)*step-20LL*10000000000LL;
 I hi=((E+err+20LL*10000000000LL)/step+2)*step-20LL*10000000000LL;
 cout<<C<<','<<J<<','<<extra<<','<<base<<','<<parity<<','<<K<<','<<n<<','<<lo<<','<<hi<<endl;
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);
 ifstream f(argv[1]);
 while(f>>C>>J>>d[0]>>d[1]){
  assert((C==3||C==5)&&(J==1||J==2));
  for(I t:d)assert(0<t&&t<10000000000LL);
  for(I&x:w)assert(f>>x&&x>0&&x<50000000000LL);
  for(I&x:b)assert(f>>x&&x>0&&x<=100000);
  for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int r=1;r<64;r++){
   I x=10000*b[i]*b[j];
   I t=sqrtl(r/8.L)*x/J;
   assert(t>0&&Z(t-1)*(t-1)*8*J*J<=Z(r)*x*x&&Z(t+1)*(t+1)*8*J*J>=Z(r)*x*x);
   amp[i][j][r]=t;
  }
  for(extra=0;extra<=1;extra++){
   base=0;parity=0;K=0;if(extra)check();
   base=1;for(parity=0;parity<=1;parity++)for(K=0;K<=4;K++)check();
   base=2;parity=1;for(K=0;K<=2;K+=2)check();
  }
 }
 assert(cin.peek()==EOF);
}
