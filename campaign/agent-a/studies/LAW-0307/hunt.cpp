#include <cstdint>
#include <iostream>
#include <random>
// Nested search over start order and the cumulative kick parity at each start.
using namespace std;
unsigned N,G[16],bad[16],total;
int ord[32],color[32];
uint64_t visits;
bool search(unsigned live,unsigned left,int k) {
    visits++;
    // Close early when possible. Drop all constraints on the other vertices formerly touching i.
    for (;;) {
        bool hit=false;
        for(unsigned a=live;a;a&=a-1) {
            int i=__builtin_ctz(a);
            unsigned others=live^(1U<<i);
            if(G[i]&left)continue;
            if(!(bad[i]&others)||!(~bad[i]&others)) {
                ord[k]=i;color[k++]=(bad[i]&others)!=0;live=others;hit=true;break;
            }
        }
        if(!hit)break;
    }
    if(!live&&!left)return true;
    // Current overlapping subfamily must itself admit an order of closures.
    for(unsigned a=live;a;) {
        bool ok=false;
        for(unsigned b=a;b;b&=b-1) {
            int i=__builtin_ctz(b);unsigned others=a^(1U<<i);
            if(!(bad[i]&others)||!(~bad[i]&others)){a=others;ok=true;break;}
        }
        if(!ok)return false;
    }
    for(unsigned a=left;a;a&=a-1) {
        int i=__builtin_ctz(a);unsigned bit=1U<<i;
        for(int p=0;p<=int(live!=0);p++){
            bad[i]=G[i]^(p?total:0);
            for(unsigned b=live;b;b&=b-1) {
                int j=__builtin_ctz(b);bad[j]=(bad[j]&~bit)|(bad[i]&(1U<<j)?bit:0);
            }
            ord[k]=i;color[k]=p;
            if(search(live|bit,left^bit,k+1))return true;
        }
    }
    return false;
}
bool run(uint64_t mask) {
    for(int i=0;i<16;i++)G[i]=0;
    int j=0;
    for(unsigned a=0;a<N;a++)for(unsigned b=a+1;b<N;b++,j++)if((mask>>j)&1){
        G[a]|=1U<<b;G[b]|=1U<<a;
    }
    total=(1U<<N)-1;visits=0;
    bool ok=search(0,total,0);
    cout<<N<<" "<<mask<<" "<<ok<<" "<<visits<<" ";
    if(ok)for(unsigned i=0;i<2*N;i++)cout<<char('A'+ord[i])<<color[i];
    else cout<<"excluded";
    cout<<endl;
    return ok;
}
int main(){
    mt19937_64 rng(307007);
    for(N=8;N<=11;N++){
        uint64_t cycle=0,ladder=0;int j=0;
        for(unsigned a=0;a<N;a++)for(unsigned b=a+1;b<N;b++,j++){
            if(b==a+1||b-a==N-1)cycle|=1ULL<<j;
            if(a<N/2&&b>=N/2&&b!=a+N/2)ladder|=1ULL<<j;
        }
        if(!run(cycle)||!run(ladder))return 0;
        for(int i=0;i<500;i++)if(!run(rng()&((1ULL<<j)-1)))return 0;
    }
    return 0;
}
