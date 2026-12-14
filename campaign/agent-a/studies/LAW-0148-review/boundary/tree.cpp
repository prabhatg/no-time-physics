#include "kernel.hpp"
using M=vector<int>;
using V=vector<pair<Key,I>>;
int cost(int i){
 for(int j:{0,6,8,11,12,14,16,18,20,24})if(i==j)return 1;
 for(int j:{2,4,7,10,9,17,23})if(i==j)return 2;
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
        for(int i=0;i<8;i++)bump(k,i,b[3+i]);
        put(out,k,{v*w*(factor*sg(parity)*wedge(b[2],a[2]))});
    }
 }
 for(auto p:used)p->clear();
 used.clear();
}
int main(int argc,char **argv){
 assert(argc==2);int d=atoi(argv[1]);assert(d>=5&&d<=7);
 init();readbasis();int excess=7-d;
 vector<pair<M,Dual>> duals;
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
   if(k<n){
    duals.clear();
    for(auto &[mon,p]:terms[k])duals.emplace_back(mon,precompute(unpack(p)));
   }
   map<M,vector<pair<const V*,const V*>>> ops;
   for(int i=1;i<n;i++)for(auto &[m,p]:terms[i])for(auto &[l,q]:terms[n-i]){
     if(cost(m)+cost(l)>n+excess)continue;
     M a=m;a.insert(a.end(),l.begin(),l.end());sort(a.begin(),a.end());
     ops[a].push_back({&p,&q});
   }
   size_t count=0,nz=0,len=0;
   auto consume=[&](const M&m,const V&q){
      for(auto &[l,f]:duals){
         if(cost(l)+cost(m)>7)continue;
         M a=m;a.insert(a.end(),l.begin(),l.end());
         eval(o,f,q,a);
      }
   };
   for(auto &[m,v]:ops){
     Chain rhs,g;
     for(auto [p,q]:v)product(rhs,*p,*q,-1);
     bool b=solve(rhs,g);
     if(n==2)assert(b);
     V u=pack(g);len+=u.size();
     if(!u.empty()){
       nz++;
       if(n<d-1)terms[n][m]=move(u);
       else consume(m,u);
     }
     if(++count%500==0)cerr<<"progress "<<n<<" "<<count<<"/"<<ops.size()<<" "<<len<<" "<<clock()/1.e6<<endl;
   }
   if(k<n&&n<d-1)for(auto &[m,q]:terms[n])consume(m,q);
   if(k==n){
    for(auto &[m,q]:terms[n]){
      auto f=precompute(unpack(q));
      for(auto &[l,r]:terms[n])if(cost(m)+cost(l)<=7){
        M a=m;a.insert(a.end(),l.begin(),l.end());eval(o,f,r,a);
      }
    }
    for(auto &[a,c]:o)for(auto &i:c){assert(i%2==0);i/=2;}
   }
   cerr<<"degree "<<n<<" "<<nz<<" nonzero chains "<<len<<" terms "<<clock()/1.e6<<endl;
 }
 emit(o,"R"+to_string(d)+".dat");
}
