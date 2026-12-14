// Alternative tensor contraction. End primitives are kept fixed.
#include "cochain.hpp"
#ifdef NDEBUG
#error Assertions required
#endif
struct Basis { vector<Key> key; vector<Chain> lift; };
Basis readModule(istream &in){
 int n; in>>n; Basis B;
 while(n--){
  int c,m;Key x{};in>>c;
  for(int i=0;i<=10;i++){int v;in>>v;x[i]=v;}
  B.key.push_back(x);in>>m;
  Chain u;
  while(m--){int a,b;in>>a>>b;x[11]=a;x[12]=b;put(u,x,{1});}
  B.lift.push_back(move(u));assert(in);
 }
 return B;
}
int preferred(int negs){
 for(int b:{4,2,8,1})if(!(b&negs))return b;
 return 0;
}
bool projectable(int m,int k){return (m==15&&k==15)||(!m&&k==4);}
// Use H = 1 tensor Hy + Hx tensor iy py. The sign for Hy is (-1)^deg_x.
Chain down(const Chain &v,Chain &p){
 Chain h;
 for(auto &[k,r]:v){
  int yy=neg(k,7),y=preferred(yy),xx=neg(k,3),x=preferred(xx);
  if((k[12]&y)&&k[12]!=y){
   Key l=k;l[12]^=y;
   put(h,l,r*sg(pc(k[11])-1+pc(k[12]&(y-1))));
  }
  if(!projectable(yy,k[12]))continue;
  if(projectable(xx,k[11])){
   Key l=k;l[11]=l[12]=0;put(p,l,r);
  }
  if((k[11]&x)&&k[11]!=x){
   Key l=k;l[11]^=x;
   R s=r*sg(pc(k[11]&(x-1)));
   if(yy==15)put(h,l,s);
   else for(int i:{1,2,4,8}){l[12]=i;put(h,l,s);}
  }
 }
 return h;
}
using Jets=array<Chain,4>;
Jets prepare(int mode){
 Jets u;
 I p=1;
 for(int n=1;n<4;n++){
  p*=12;
  Chain rhs;
  for(int h=1;h<n;h++)cup(rhs,u[h],u[n-h],-1);
  assert(solve(rhs,u[n]));
  auto fill=[&](int i,R z){axpy(u[n],A[i],z*p);};
  if(mode>=12){
    if(n==1)fill(mode,{1});
    for(auto &[k,r]:u[n]){
       bool x=k[0]==0||(k[0]>=2&&k[0]<=5)||k[0]==10;
       bool y=k[1]==1||(k[1]>=6&&k[1]<=9)||k[1]==11;
       assert(mode<18?x&&(y||k[1]==12):!x&&k[0]!=12&&(!y));
    }
    if(n>1)assert(u[n].empty());
  }else{
    if(n==1){fill(16,{1});fill(21,{3});fill(24,{1});}
    if(n==2&&mode){
      for(int i:{2,4})axpy(u[n],A[i],{0,3*p/2});
      axpy(u[n],A[7],{0,0,-15*p/4});axpy(u[n],A[17],{0,0,-3*p/2});
    }
    if(n==3&&mode)axpy(u[n],A[23],{0,-3*p/2});
  }
  delta(rhs,u[n],-1);cech(rhs,u[n],-1);assert(rhs.empty());
 }
 return u;
}
void transfer(int mode,const Jets &u,const Basis &in,const Basis &out,int deg){
 for(int j=0;j<int(in.lift.size());j++){
   Jets v;
   v[0]=in.lift[j];
   for(int n=0;n<4;n++){
     Chain rhs,projection;
     delta(rhs,v[n],1);
     for(int i=1;i<=n;i++)cup(rhs,u[i],v[n-i],1);
     if(mode>=12&&n>=2)assert(rhs.empty());
     for(int step=0;!rhs.empty();step++){
       assert(step<=7);
       Chain h=down(rhs,projection);rhs.clear();
       delta(rhs,h,-1);
       for(auto &[k,r]:h)put(v[n],k,r*(-1));
     }
     for(auto &[k,r]:projection){
       int i=find(out.key.begin(),out.key.end(),k)-out.key.begin();assert(i<int(out.key.size()));
       cout<<mode<<" "<<deg<<" "<<n<<" "<<i<<" "<<j<<" "<<r.a<<" "<<r.b<<" "<<r.c<<"\n";
     }
   }
 }
}
int main(){
 init();readbasis();
 ifstream input("module.txt");
 Basis B0=readModule(input),B1=readModule(input),B2=readModule(input);
 for(int mode:{12,13,16,17,18,19,22,23,0,1}){
   Jets v=prepare(mode);
   transfer(mode,v,B0,B1,0);
   transfer(mode,v,B1,B2,1);
   cerr<<mode<<" OK"<<endl;
 }
 return 0;
}
