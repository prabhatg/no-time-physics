#include "kernel.hpp"
vector<int> indices;
int type,i1,i2,i3;
void traces(const Chain& rhs,int scale,int n){
 for(int j=0;j<26;j++){
    R sum{};
    for(auto &e:A[j]){
        Key a=e.k;
        if((a[11]&(a[11]+1))||(a[12]&(a[12]+1)))continue;
        Key b=a; swap(b[0],b[1]);b[2]^=7;
        for(int i=3;i<11;i++)b[i]=-1-a[i];
        b[11]=16-last(a[11]);b[12]=16-last(a[12]);
        if(!n){needed.insert(b);continue;}
        auto it=rhs.find(b); if(it==rhs.end())continue;
        int parity=degree(a[1])+(pc(a[12])-1)*(pc(b[11])-1)
              +internal(a)*(pc(b[11])+pc(b[12])-2+pc(b[2]));
        sum.inc((it->second*(scale*sg(parity)*wedge(b[2],a[2])*e.n))/e.d);
    }
    R other{};
    for(auto &e:A[j]){
        Key b=e.k;
        if(b[11]!=16-first(b[11])||b[12]!=16-first(b[12]))continue;
        Key a=b; swap(a[0],a[1]);a[2]^=7;
        for(int i=3;i<11;i++)a[i]=-1-b[i];
        a[11]=2*first(b[11])-1;a[12]=2*first(b[12])-1;
        if(!n){needed.insert(a);continue;}
        auto it=rhs.find(a); if(it==rhs.end())continue;
        int parity=degree(a[1])+(pc(a[12])-1)*(pc(b[11])-1)
              +internal(a)*(pc(b[11])+pc(b[12])-2+pc(b[2]));
        other.inc((it->second*(scale*sg(parity)*wedge(b[2],a[2])*e.n))/e.d);
    }
    other.inc(sum*(-1));assert(other.zero());
    if(!sum.zero()){cout<<j<<" "<<sum.a;for(int v:indices)cout<<" "<<v;cout<<"\n";}
 }
}
vector<vector<int>> P={{0,2,3},{1,2,3},{4,6,7},{5,6,7},{0,5},{1,4},{2,6},{3,7},{0,4}};
void U(Chain& out,int i,const Chain& in,int factor=-1){
 int d=i<2?10:i<4?11:12, bit=1<<(d-10);
 for(auto &[k,v]:in){
    R r=v*(12*factor*sg(pc(k[11])+pc(k[12])));
    int m=k[2];
    if(m&bit){
       Key q=k;q[2]^=bit;
       for(int l:P[i])bump(q,l,1);
       put(out,q,r*sg(pc(m&(bit-1))));
    }
    for(int l:P[i]){
       if(k[1]!=l+2&&k[0]!=d)continue;
       Key a=k;for(int p:P[i])if(p!=l)bump(a,p,1);
       R y=r/(d==12?1:3);
       if(k[1]==l+2){Key q=a;q[1]=d;put(out,q,y*sg(pc(m)));}
       if(k[0]==d){a[0]=l+2;put(out,a,y*(-sg(internal(k))));}
    }
 }
}
void verify(Chain &v,Chain&z){
 assert(solve(v,z));delta(v,z,-1);cech(v,z,-1);assert(v.empty());
}
void record(int t,int i,int j,int k,Chain&w){
 Chain q;delta(q,w,1);cech(q,w,1);assert(q.empty());
 type=t;i1=i;i2=j;i3=k;traces(w,1,1);
}
void sym(Chain&w,const Chain&a,const Chain&b){cup(w,a,b,-1);cup(w,b,a,-1);}
