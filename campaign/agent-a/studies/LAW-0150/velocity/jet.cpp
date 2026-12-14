#include "operators.hpp"
using Id=vector<int>;
using Blocks=map<Id,Chain>;
Blocks v[7];
bool dualMode;
int cost[]={2,1,2,1,2,2,1,1,4};
Id join(Id a,Id b){a.insert(a.end(),b.begin(),b.end());sort(a.begin(),a.end());return a;}
void read(Blocks& o,string name){
 ifstream f(name);int n;f>>n;assert(f);
 while(n--){
   int c,d;f>>c;Id m(c);for(int &i:m)f>>i;f>>d;
   for(int i=0;i<26;i++){
     I r;f>>r;assert(f);
     if(r)axpy(o[m],A[i],R{r}*((name=="third.txt"||name=="nilc.txt"?1728*275:144)*(dualMode && count(m.begin(),m.end(),1)?3:1))/d);
   }
 }
}
int main(int argc,char**argv){
 init();readbasis();int last=atoi(argv[1]);assert(last==5||last==6);
 for(int i:{16,21,24})axpy(v[1][{}],A[i],{i==21?36:12});
 dualMode=argc==3; assert(!dualMode||last==6);
 Blocks extra[4];read(extra[2],last==5?"b.txt":dualMode?"nilb.txt":"second.txt");
 Chain tmp;traces(tmp,1,0);
 if(last==6)read(extra[3],dualMode?"nilc.txt":"third.txt");
 for(int n=2;n<=last;n++){
  using Pair=tuple<Chain*,Chain*,int>;
  map<Id,vector<Pair>> prod;
  map<Id,vector<pair<int,Chain*>>> shape;
  for(int i=1;i<n;i++)for(auto &[a,r]:v[i])for(auto &[b,s]:v[n-i])
    prod[join(a,b)].emplace_back(&r,&s,last==6 && n/3>i/3+(n-i)/3 ? 275:1);
  for(int i=0;i<9;i++)if(n>cost[i] && !(last==6&&!dualMode&&i==1))for(auto &[b,r]:v[n-cost[i]]){
    auto m=join({i},b);prod[m];shape[m].emplace_back(i,&r);
  }
  size_t terms=0;
  for(auto &[m,ops]:prod){
    if(dualMode && count(m.begin(),m.end(),1)>1)continue;
    Chain w;
    for(auto [a,b,k]:ops)cup(w,*a,*b,-k,n==last);
    for(auto [i,b]:shape[m]){
      int factor=(dualMode&&i==1)?3:1;for(int j=1;j<cost[i];j++)factor*=12;
      if(last==6)for(int j=(n-cost[i])/3;j<n/3;j++)factor*=275;
      U(w,i,*b,-factor);
    }
    if(n==last){indices=m;traces(w,-1,1);}
    else if(!w.empty()){
      Chain q;verify(w,q);
      terms+=q.size();if(!q.empty())v[n][m]=move(q);
    }
  }
  if(n<4)for(auto &[m,b]:extra[n])for(auto &[k,r]:b)put(v[n][m],k,r);
  cerr<<n<<" monomials "<<prod.size()<<" primitive terms "<<terms<<" CPU "<<clock()/1.e6<<endl;
 }
}
