#include "kernel.hpp"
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
    if(!sum.zero())cout<<"trace "<<n<<" "<<j<<" "<<sum.a<<" "<<sum.b<<" "<<sum.c<<endl;
 }
}
int main(int argc,char** argv){
 init();readbasis();Chain U[6];I p=1;
 Chain dummy;traces(dummy,1,0);
 for(int n=1;n<=5;n++){
    p*=12;
    Chain rhs;
    for(int i=1;i<n;i++)cup(rhs,U[i],U[n-i],-1,n==5);
    cout<<"degree "<<n<<" source "<<rhs.size()<<" scale "<<p<<endl;
    traces(rhs,-1,n);
    if(n==5)break;
    assert(solve(rhs,U[n]));
    auto plus=[&](int j,I r){axpy(U[n],A[j],{r});};
    if(n==1){plus(12,p);plus(16,p);plus(18,3*p);plus(20,4*p);plus(21,3*p);plus(24,p);}
    if(n==2){plus(7,-8*p);plus(9,-2*p);plus(23,4*p);plus(8,-40*p/3);}
    if(n==3&&argc==1){plus(3,3*p);plus(5,3*p);plus(7,-476*p/3);plus(19,-10*p);plus(22,-8*p/3);}
    delta(rhs,U[n],-1);cech(rhs,U[n],-1);assert(rhs.empty());
    cout<<"cochain "<<U[n].size()<<" residual "<<rhs.size()<<endl;
 }
}
