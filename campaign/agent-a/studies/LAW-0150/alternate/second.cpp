#include "cochain.hpp"
using W=array<int,5>;
using Blocks=map<W,Chain>;
W E={0,0,0,0,2};
W weight(Key k){
 W a={};
 for(int i=0;i<4;i++){
   int x=k[3+i]+(k[0]==i+2)-(k[1]==i+2);
   int y=k[7+i]+(k[0]==i+6)-(k[1]==i+6);
   a[i]=(x-y+300)%3;
   if(!i)a[4]=(x+300)%3;
 }
 return a;
}
W add(W u,W v,int s=1){
 for(int i=0;i<5;i++)u[i]=(u[i]+s*v[i]+3)%3;
 return u;
}
Blocks split(Chain &z){
 Blocks b;
 for(auto &[k,v]:z)put(b[weight(k)],k,v);
 return b;
}
void top(){
 piv.clear();
 ifstream f("top.txt");int m;f>>m;assert(m==90);
 for(int i=0;i<m;i++){
    Column im=readcol(f),pre=readcol(f);
    assert(i==0||piv.back().first[0].k<im[0].k);
    piv.emplace_back(move(im),move(pre));
 }
}
Blocks Aseries[6];
void jet(){
 Chain U[6];I p=1;
 for(int n=1;n<=5;n++){
    p*=12;Chain rhs;
    for(int i=1;i<n;i++)cup(rhs,U[i],U[n-i],-1);
    assert(solve(rhs,U[n]));
    auto plus=[&](int j,R r){axpy(U[n],A[j],r);};
    if(n==1){plus(16,{p});plus(21,{3*p});plus(24,{p});}
    if(n==2){
        plus(2,{0,3*p/2});plus(4,{0,3*p/2});
        plus(7,{0,0,-15*p/4});plus(17,{0,0,-3*p/2});
    }
    if(n==3)plus(23,{0,-3*p/2});
    if(n==4){plus(3,{18*p});plus(5,{10*p});plus(19,{14*p});}
    delta(rhs,U[n],-1);cech(rhs,U[n],-1);assert(rhs.empty());
    Aseries[n]=split(U[n]);
    cout<<"MC "<<n<<" verified "<<U[n].size()<<" weights "<<Aseries[n].size()<<endl;
 }
}
// Alternate product written in Koszul order left then right.
int productSign(const Key &a, const Key &b) {
 int f=degree(a[1])-degree(a[0]);
 int n=(pc(a[12])-1)*(pc(b[11])-1)+(f-pc(a[2]))*(pc(b[11])+pc(b[12])-2)+f*pc(b[2]);
 for(int l=0;l<3;l++) for(int m=0;m<l;m++) n+=((a[2]>>l)&1)*((b[2]>>m)&1);
 return sg(n);
}
void prod(Chain &out,const Chain &x,const Chain &y,int scale) {
 vector<pair<Key,R>> table[13][9][9];
 for(const auto &[k,r]:y)table[k[1]][first(k[11])][first(k[12])].emplace_back(k,r);
 for(const auto &[a,u]:x)
 for(const auto &[b,v]:table[a[0]][last(a[11])][last(a[12])]){
    if(a[2]&b[2])continue;
    Key c=b;c[1]=a[1];c[2]|=a[2];c[11]|=a[11];c[12]|=a[12];
    for(int i=0;i<8;i++)bump(c,i,a[3+i]);
    put(out,c,(u*v)*(scale*productSign(a,b)));
 }
}
R trace(const Chain &x){
 R r{};
 for(auto &[k,v]:x)if(k[0]==k[1] && k[2]==7 && k[11]==15 && k[12]==15 &&
   all_of(k.begin()+3,k.begin()+11,[](int i){return i==-1;})) r.inc(v*sg(degree(k[0])));
 return r;
}
// Direct sparse end pairing. The shared endpoint is in both faces.
R pairTrace(const Chain &x,const Chain &y,int scale){
 R z{};
 for(auto &[a,u]:x){
    if(a[11]+1!=2*last(a[11]) || a[12]+1!=2*last(a[12]))continue;
    Key b=a;
    swap(b[0],b[1]);b[2]^=7;
    for(int i=3;i<=10;i++) b[i]=-1-a[i];
    for(int i:{11,12}) b[i]=16-last(a[i]);
    auto it=y.find(b);
    if(it!=y.end()) z.inc((u*it->second)*(scale*productSign(a,b)*sg(degree(a[1]))));
 }
 return z;
}
// New y-first transfer. Retraction of regular sections takes the last point.
// Solve dT=rhs, then require equality on every retained Laurent coefficient.
Chain primitive(Chain& rhs) {
 Chain T,projection,cur=move(rhs);
 rhs=cur;
 for(int j=0;j<=6;j++){
    Chain h;
    for(auto &[k,r]:cur){
        int sign=sg(pc(k[11])-1);
        int q=neg(k,7), p=neg(k,3);
        if(q!=15){
            int m=last(15^q);
            if((k[12]&m) && k[12]!=m){
                Key l=k; l[12]^=m;
                put(h,l,r*(sign*sg(pc(k[12]&(m-1)))));
            }
        }
        bool yTop=q==15 && k[12]==15;
        if(!yTop && !(q==0&&k[12]==8))continue;
        if(p!=15){
            int m=last(15^p);
            if((k[11]&m) && k[11]!=m){
                Key l=k;l[11]^=m;
                R u=r*sg(pc(k[11]&(m-1)));
                if(yTop)put(h,l,u);
                else for(int b:{1,2,4,8}){l[12]=b;put(h,l,u);}
            }
        }
        if((p==15 && k[11]==15) || (p==0&&k[11]==8)){
            Key l=k;l[11]=l[12]=0;put(projection,l,r);
        }
    }
    cur.clear();
    if(h.empty())break;
    assert(j<6);
    for(auto &[k,r]:h)put(T,k,r);
    delta(cur,h,-1);
 }
 for(auto &[col,pre]:piv){
    auto it=projection.find(col.front().k);
    if(it==projection.end())continue;
    auto u=it->second*(-1);
    axpy(T,pre,u);axpy(projection,col,u);
 }
 assert(projection.empty());
 cech(rhs,T,-1);delta(rhs,T,-1);assert(rhs.empty());
 return T;
}
struct Op {string tag;vector<int> indices;int target;W wt;};
Chain derivative(const Chain &x,Op op){
 Chain y;int bit=1<<(op.target-10);
 for(auto &[k,r]:x){
    int sign=sg(pc(k[11])+pc(k[12]));
    if(k[2]&bit){
        Key l=k;l[2]^=bit;
        for(int i:op.indices)bump(l,i,1);
        put(y,l,r*(sign*sg(pc(k[2]&(bit-1)))));
    }
    for(int i:op.indices)for(bool left:{false,true}){
        Key l=k;
        int c;
        if(left){
            if(k[1]!=2+i)continue;
            l[1]=op.target;c=sg(pc(k[2]));
        }else{
            if(k[0]!=op.target)continue;
            l[0]=2+i;c=-sg(degree(k[1])-degree(k[0])-pc(k[2]));
        }
        for(int j:op.indices)if(i!=j)bump(l,j,1);
        put(y,l,(r*(c*sign))/(op.target==12?1:3));
    }
 }
 for(auto &[k,v]:y)assert(weight(k)==add(weight(x.begin()->first),op.wt));
 return y;
}
set<W> want[6];
void backprop(){
 for(int n=5;n>=1;n--){
    want[n].insert(E);
    for(int i=1;i<n;i++)for(auto &[w,x]:Aseries[i])for(auto z:want[n])
       want[n-i].insert(add(z,w,-1));
    cout<<"retained weights at "<<n<<" "<<want[n].size()<<endl;
 }
}
void run(Op op,bool reverse){
 Blocks T[6];
 for(int n=1;n<=5;n++){
    Chain P;R paired{},bracket{};
    for(int i=1;i<=n;i++)for(auto &[w,u]:Aseries[i])for(auto &[z,v]:Aseries[n+1-i]){
      if(!want[n].count(add(add(w,z),op.wt)))continue;
      auto dv=derivative(v,op);
      auto &a=reverse?dv:u,&b=reverse?u:dv;
      if(n<5)prod(P,a,b,i);
      paired.inc(pairTrace(a,b,i));
    }
    if(n<5){auto d=trace(P);d.inc(paired*(-1));assert(d.zero());}
    for(int i=1;i<n;i++)for(auto &[w,u]:Aseries[i])for(auto &[z,v]:T[n-i]){
      if(!want[n].count(add(w,z)))continue;
      if(n<5){prod(P,v,u,1);prod(P,u,v,-1);}
      bracket.inc(pairTrace(v,u,1));bracket.inc(pairTrace(u,v,-1));
    }
    R value=paired;value.inc(bracket);
    auto print=[](R r){cout<<r.a<<" "<<r.b<<" "<<r.c;};
    cout<<op.tag<<" order "<<n<<" reverse "<<reverse<<" bare ";print(paired);cout<<" descent ";print(bracket);cout<<" sum ";print(value);
    if(n<5){
      auto d=trace(P);d.inc(value*(-1));assert(d.zero());
      auto z=primitive(P);
      cout<<" primitive "<<z.size();
      T[n]=split(z);for(auto &[k,v]:T[n])assert(want[n].count(k));
    }
    cout<<endl;
 }
}
int main(int argc,char**argv){
 init();readbasis();jet();top();backprop();
 for(Op op:vector<Op>{{"X0",{0,2,3},10,{}},{"Y0",{4,6,7},11,{}},{"X1",{1,2,3},10,{}},{"b01",{0,5},12,{}},{"b10",{1,4},12,{}}}){
    if(argc==2&&op.tag!=argv[1])continue;
    for(int i:op.indices){
        op.wt[i%4]=(op.wt[i%4]+(i<4?1:2))%3;
        if(i==0)op.wt[4]++;
    }
    for(bool r:{false,true})run(op,r);
 }
}
