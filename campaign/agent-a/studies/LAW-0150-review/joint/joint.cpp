#ifdef FUSED
#include "fastops.hpp"
#else
#include "operators.hpp"
#endif
#include "phase.hpp"
using M=vector<int>;
using V=vector<pair<Key,I>>;
int cost(int i){
 for(int j:{0,6,8,11,12,14,16,18,20,24})if(i==j)return 1;
 if(i==34)return 4;
 for(int j:{27,29,32,33})if(i==j)return 1;
 for(int j:{1,2,3,4,5,7,10,9,17,19,21,22,23,26,28,30,31})if(i==j)return 2;
 return 3;
}
int cost(const M &m){int r=0;for(int j:m)r+=cost(j);return r;}
using Out=map<M,array<I,26>>;
void emit(Out &o,string path){
 ofstream out(path);
 for(auto &[m,cols]:o)for(int i=0;i<26;i++)if(cols[i]){
   out<<i;for(int j:m)out<<" "<<j;out<<" "<<cols[i]<<"\n";
 }
}
void eval(Out&o,const Dual &p,const V&q,M a){
 sort(a.begin(),a.end());
 auto &r=o[a];
 for(auto &[k,v]:q){
    auto it=p.find(k);if(it==p.end())continue;
    for(auto &[j,t]:it->second)r[j]+=t*v;
 }
}
V pack(Chain &q){
 V v;v.reserve(q.size()); for(auto &[k,r]:q){assert(!r.b&&!r.c);v.push_back({k,r.a});}return v;
}
Chain unpack(const V &p){
 Chain v; v.reserve(p.size());for(auto &[k,r]:p)v.emplace(k,R{r});return v;
}
map<M,V> terms[7];
void product(Chain &out,const V &l,const V &r,int factor){
 static thread_local V rows[13][16][16];
 static thread_local vector<V*> used;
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
        for(int i=0;i<8;i++)bump(k,i,b[3+i]);
        put(out,k,{v*w*(factor*sg(parity)*wedge(b[2],a[2]))});
    }
 }
 for(auto p:used)p->clear();
 used.clear();
}
#include "shape.hpp"
int main(int argc,char **argv){
 assert(argc==2);int d=atoi(argv[1]);assert(d>=3&&d<=7);
 init();readbasis();initialize(d);int excess=7-d;
 unordered_map<Key,vector<tuple<const M*,int,I>>,Hash> duals;
 auto prepare=[&](int k){
   duals.clear();
   for(auto &[mon,p]:terms[k]){
     auto f=precompute(unpack(p));
     for(auto &[key,col]:f)for(auto &[j,r]:col)if(d<7||tangent(j))
        duals[key].emplace_back(&mon,j,r);
   }
 };
 for(int i=0;i<26;i++)if(cost(i)<=1+excess){
  Chain g;axpy(g,A[i],{12});
  if(i==24)axpy(g,A[21],{36});
  if(i==11)axpy(g,A[9],{-12});
  if(i==8)axpy(g,A[10],{-12});
  terms[1][{i}]=pack(g);
 }
 Out o;
 for(int n=2;n<=d-1;n++){
   int k=d-n;
   if(k<n)prepare(k);
   map<M,vector<tuple<const V*,const V*,int>>> ops;
   for(int i=1;i<n;i++)for(auto &[m,p]:terms[i])for(auto &[l,q]:terms[n-i]){
     if(cost(m)+cost(l)>n+excess)continue;
     M a=m;a.insert(a.end(),l.begin(),l.end());sort(a.begin(),a.end());
     if(useful(a,d))ops[a].push_back({&p,&q,-1});
   }
   for(auto &[m,p]:terms[n-1])for(int i=0;i<9;i++)if(cost(m)+cost(i+26)<=n+excess){
     M a=m;a.push_back(26+i);sort(a.begin(),a.end());
     if(useful(a,d))ops[a].push_back({&p,nullptr,i});
   }
   size_t nz=0,len=0;
   auto consume=[&](Out &o,const M&m,const V&q){
      for(auto &[key,r]:q){
         auto i=duals.find(key);if(i==duals.end())continue;
         for(auto &[l,j,t]:i->second){
           if(cost(*l)+cost(m)>7)continue;
           M a=m;a.insert(a.end(),l->begin(),l->end());sort(a.begin(),a.end());
           o[a][j]+=t*r;
         }
      }
   };
   vector<decltype(ops.begin())> it;
   for(auto p=ops.begin();p!=ops.end();p++)it.push_back(p);
   cerr<<"starting "<<n<<" "<<it.size()<<endl;
   #pragma omp parallel for schedule(dynamic) reduction(+:len,nz)
   for(int t=0;t<int(it.size());t++){
     auto &[m,v]=*it[t];
     Chain rhs,g;
     for(auto [p,q,i]:v)if(q)product(rhs,*p,*q,-1);else applyU(rhs,i,*p);
     solve(rhs,g);
     W w=wt(m);for(auto &[key,r]:g)assert(weight(key)==w);
     V u=pack(g);len+=u.size();
     if(!u.empty()){
       nz++;
       if(n<d-1){
         #pragma omp critical
         terms[n][m]=move(u);
       } else {
         Out partial;consume(partial,m,u);shape(partial,m,u,d);
         #pragma omp critical
         for(auto &[a,r]:partial)for(int j=0;j<26;j++)o[a][j]+=r[j];
       }
     }
     if(t%1000==0)cerr<<"progress "<<n<<" "<<t<<"/"<<ops.size()<<" "<<len<<" "<<clock()/1.e6<<endl;
   }
   if(k<n&&n<d-1)for(auto &[m,q]:terms[n])consume(o,m,q);
   if(k==n){
    prepare(k);
    for(auto &[m,q]:terms[n])consume(o,m,q);
    for(auto &[a,c]:o)for(auto &i:c){assert(i%2==0);i/=2;}
   }
   cerr<<"degree "<<n<<" "<<nz<<" nonzero chains "<<len<<" terms "<<clock()/1.e6<<endl;
 }
 emit(o,"A"+to_string(d)+".dat");
}
