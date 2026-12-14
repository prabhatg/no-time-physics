// Single rational 0111 jet. Run with assertions enabled and -ftrapv.
#include "kernel.hpp"
using V=vector<pair<Key,I>>;
// The kernel preserves each of these weights and cup adds them.
using W=array<int,5>;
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
// At order seven only, retain precisely keys that can pair with a
// basis column on at least one side. The lower solves use all keys.
void product(Chain &out,const V &l,const V &r,int factor,bool terminal){
 static V rows[13][16][16];
 static vector<V*> used;
 for(auto &[k,v]:l){
    auto &q=rows[k[0]][last(k[11])][last(k[12])];
    if(q.empty())used.push_back(&q);
    q.push_back({k,v});
 }
 for(auto &[b,w]:r){
    int cx=pc(b[11])-1,cy=pc(b[12])-1;
    for(auto &[a,v]:rows[b[1]][first(b[11])][first(b[12])]){
        if(a[2]&b[2])continue;
        int parity=(pc(a[12])-1)*cx + internal(a)*(cx+cy+pc(b[2]));
        Key k=a;k[0]=b[0]; k[2]|=b[2]; k[11]|=b[11]; k[12]|=b[12];
        if(terminal && (k[11]!=16-first(k[11])||k[12]!=16-first(k[12]))
                    && ((k[11]&(k[11]+1))||(k[12]&(k[12]+1))))continue;
        for(int i=0;i<8;i++)bump(k,i,b[3+i]);
        if(terminal && !needed.count(k))continue;
        put(out,k,{v*w*(factor*sg(parity)*wedge(b[2],a[2]))});
    }
 }
 for(auto p:used)p->clear();
 used.clear();
}
I rows[8][26]{};
// n=0 initializes needed. For n>=1 check the two cup orders.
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
    assert(!sum.b&&!sum.c&&other.a==sum.a);
    rows[n][j]+=sum.a;
 }
}
// Same scaling as LAW-0150 jet.py, divided by 3^n.
I unit(int n){I p=n>=4?55:1;while(n--)p*=12;return p;}
void dump(int n,const V& u,bool exchange){
 const int P[]={1,0,6,7,8,9,2,3,4,5,11,10,12};
 for(auto [k,v]:u){
   if(exchange){
      v*=sg((pc(k[11])-1)*(pc(k[12])-1)+((k[2]&3)==3));
      k[0]=P[k[0]];k[1]=P[k[1]];k[2]=(k[2]&4)+2*(k[2]&1)+(k[2]&2)/2;
      for(int i=3;i<7;i++)swap(k[i],k[i+4]);
      swap(k[11],k[12]);
   }
   cout<<n;
   for(auto j:k)cout<<" "<<int(j);
   cout<<" "<<v<<" "<<unit(n)<<"\n";
 }
}
int main(int argc,char **argv){
 assert(argc==5); // input, 17 or 34, last degree (1..7), dump through (0..6)
 ios::sync_with_stdio(false);
 init();readbasis();traces({},1,0);
 ifstream f(argv[1]); int fam=stoi(argv[2]),end=stoi(argv[3]),save=stoi(argv[4]);
 assert((fam==17||fam==34)&&end>=1&&end<=7&&save>=0&&save<=6);
 I freepart[7][26]{},p=1;
 for(int i=1;i<=4;i++){
   p*=3;
   for(auto &x:freepart[i]){f>>x;assert(f&&x%p==0);x/=p;}
 }
 string extra;assert(!(f>>extra));
 map<W,V> u[6];
 Chain terminal;
 for(int n=1;n<=min(end,6);n++){
    map<W,vector<tuple<const V*,const V*,int>>> pairs;
    for(int i=1;i<n;i++)for(auto &[w,l]:u[i])for(auto &[t,r]:u[n-i])
      pairs[add(w,t)].emplace_back(&l,&r,-unit(n)/unit(i)/unit(n-i));
    map<W,vector<int>> plus;
    for(int j=0;j<26;j++)if(freepart[n][j]){
       auto w=weight(A[j][0].k);plus[w].push_back(j);pairs[w];
    }
    size_t count=0,src=0;
    for(auto &[w,v]:pairs){
      Chain rhs,g;
      for(auto [l,r,c]:v)product(rhs,*l,*r,c,false);
      src+=rhs.size();
      traces(rhs,-1,n);
      assert(solve(rhs,g));
      for(int j:plus[w])axpy(g,A[j],{freepart[n][j]});
      delta(rhs,g,-1);cech(rhs,g,-1);assert(rhs.empty());
      count+=g.size();
      V q;q.reserve(g.size());
      for(auto &[k,r]:g){assert(weight(k)==w&&!r.b&&!r.c);q.emplace_back(k,r.a);}
      if(n<=save){sort(q.begin(),q.end());dump(n,q,fam==34);}
      // Larger factor n=4,5,6. Every ordered 7-split occurs once.
      if(end==7&&n>=4)for(auto &[t,r]:u[7-n]){
        product(terminal,q,r,1,true);product(terminal,r,q,1,true);
      }
      if(n<6&&!q.empty())u[n][w]=move(q);
    }
    cerr<<"degree "<<n<<" source "<<src<<" terms "<<count<<" residual 0\n";
 }
 if(end==7)traces(terminal,1,7);
 const int T[]={6,7,8,9,10,11,0,1,2,3,4,5,18,19,20,21,23,22,12,13,14,15,17,16,25,24};
 for(int n=2;n<=end;n++){
    cerr<<"R"<<n<<" / "<<unit(n);
    for(int j=0;j<26;j++)cerr<<" "<<rows[n][fam==17?j:T[j]];
    cerr<<"\n";
 }
 cout.flush();assert(cout);
}
