#define main huntMain
#include "hunt.cpp"
#undef main
#include <algorithm>
#include <vector>
#include <set>
#include <cassert>
using U=uint64_t;
int bit(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int adj(U g,int i,int j){return i!=j&&((g>>bit(i,j))&1);}
U lexmask(U g,int n){
    int k=0;U m=0;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++,k++)m|=U(adj(g,i,j))<<k;
    return m;
}
U canon(U g,int n){
    // Invariant partitions. Every graph is tried modulo all permutations within each cell.
    int a[12],d[12]={},b[12]; U sig[12]={};
    for(int i=0;i<n;i++){a[i]=i;for(int j=0;j<n;j++)d[i]+=adj(g,i,j);}
    for(int i=0;i<n;i++){
        sig[i]=U(d[i])<<40;
        for(int j=0;j<n;j++)if(adj(g,i,j))sig[i]+=U(1)<<(4*d[j]);
    }
    sort(a,a+n,[&](int i,int j){return sig[i]==sig[j]?i<j:sig[i]<sig[j];});
    int sz=0;b[sz++]=0;
    for(int i=0;i<n;){
        int j=i+1;while(j<n&&sig[a[j]]==sig[a[i]])j++;
        bool twins=true;
        for(int l=i+1;l<j&&twins;l++)for(int k=0;k<n;k++)
            if(k!=a[i]&&k!=a[l]&&adj(g,a[i],k)!=adj(g,a[l],k))twins=false;
        if(twins)for(int k=i+1;k<j;k++)b[sz++]=k;
        b[sz++]=j;i=j;
    }
    U best=~U(0);
    for(;;){
        U y=0;
        for(int j=1;j<n;j++)for(int i=0;i<j;i++)y|=U(adj(g,a[i],a[j]))<<bit(i,j);
        best=min(best,y);
        int t=1;while(t<sz&&!next_permutation(a+b[t-1],a+b[t]))t++;
        if(t==sz)return best;
    }
}
bool evaluate(U m,U &fp){
    for(int i=0;i<16;i++)G[i]=0;
    int k=0;
    for(unsigned i=0;i<N;i++)for(unsigned j=i+1;j<N;j++,k++)if(m>>k&1){G[i]|=1U<<j;G[j]|=1U<<i;}
    total=(1U<<N)-1;visits=0;
    if(!search(0,total,0))return false;
    unsigned seen=0,active=0,prior=0;U measure=0;
    fp=fp*1000003+m;
    for(unsigned i=0;i<2*N;i++){
        if(color[i]!=prior){
            int j=0;
            for(unsigned x=0;x<N;x++)for(unsigned y=x+1;y<N;y++,j++)
                if((active>>x&1)&&(active>>y&1))measure^=U(1)<<j;
        }
        prior=color[i];active^=1U<<ord[i];seen|=active;
        fp=fp*257+2*ord[i]+prior;
    }
    assert(seen==total&&!active&&measure==m);return true;
}
int main(){
    U f=0;N=9;
    for(int v=0;v<10;v++){
        int k=0,l=0;U m=0;
        for(int i=0;i<10;i++)for(int j=i+1;j<10;j++,k++)if(i!=v&&j!=v)m|=((23939705690940ULL>>k)&1)<<l++;
        bool ok=evaluate(m,f);cout<<"delete "<<v<<" "<<m<<" "<<ok<<endl;
    }
    set<U> reps{0};
    for(N=2;N<=9;N++){
        set<U> next;
        for(U g:reps)for(U a=0;a<(1U<<(N-1));a++)next.insert(canon(g|(a<<bit(0,N-1)),N));
        reps.swap(next);cout<<"orbits "<<N<<" "<<reps.size()<<endl;
        int count=0;U fingerprint=0;
        for(U g:reps){
            U m=lexmask(g,N);
            if(!evaluate(m,fingerprint)){cout<<"excluded "<<N<<" "<<m<<" after "<<count<<endl;return 0;}
            count++;
        }
        cout<<"verified "<<N<<" "<<count<<" "<<fingerprint<<endl;
    }
}
