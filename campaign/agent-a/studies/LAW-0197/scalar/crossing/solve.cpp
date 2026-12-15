#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
using I=long long;
const I S=10000000000LL;
int C,J,extra,base,parity,K;
I w[8],b[8],d[2];
struct Edge{int i,j;double c;};
vector<Edge> edges;
vector<double>D;
vector<U> states;
unordered_map<U,int> idx;
U pack(vector<int> v){
 sort(v.begin(),v.end());U z=0; for(int t:v) z=z*128+t+1;return z;
}
vector<int> unpack(U z){
 vector<int> v;while(z){v.push_back(z%128-1);z/=128;}return v;
}
int e(int i){return i<64?((i/8)%2):1;}
void gen(vector<int>&v,vector<int>& tags,int j,int k,int x,I cost){
 if(x>C)return;
 if(j==int(tags.size())){
  if(k%8==K&&x%2==parity){
   U a=pack(v);
   idx[a]=states.size();states.push_back(a);D.push_back(double(cost)/S);
  }
  return;
 }
 int tag=tags[j];
 int l=j&&tags[j-1]==tag?v.back():tag;
 for(int y=l;y<tag+(tag==64?8:16);y++){
  v.push_back(y);gen(v,tags,j+1,k+y%8,x+e(y),cost+w[y%8]+(tag==64?0:d[e(y)]));v.pop_back();
 }
}
void setup(){
 states.clear();idx.clear();edges.clear();D.clear();
 for(int z=0;z<=2*extra;z++){
  vector<int> tags,v;
  if(base)tags.push_back(0);
  if(base==2)tags.push_back(32);
  if(z){tags.push_back((z-1)*32);tags.push_back((z-1)*32+16);}
  sort(tags.begin(),tags.end());
  for(int n=0;n<=C;n++){
   gen(v,tags,0,0,0,0);tags.push_back(64);
  }
 }
 assert(states.size()==idx.size());
 for(int l=0;l<(int)states.size();l++){
  auto a=unpack(states[l]);int x=0,m=0;
  for(int y:a){x+=e(y);m+=(y<64);}
  auto emit=[&](vector<int> t,int q,int i,int j,int count){
    int mult=count*(1+std::count(t.begin(),t.end(),64+q));
    t.push_back(64+q);
    auto it=idx.find(pack(t));assert(it!=idx.end());
    edges.push_back({l,it->second, double(b[i%8]*b[j%8])/S/J*sqrt(mult/8.)});
  };
  auto occ=[&](int y){return count(a.begin(),a.end(),y);};
  for(int r=0;r<int(a.size());r++){
   int i=a[r];if(i>=64||(r&&i==a[r-1]))continue;
   if(x+2-2*e(i)<=C)for(int q=0;q<8;q++){
    int j=i/16*16+(1-e(i))*8+(8+i-q)%8;
    auto t=a;t[r]=j;emit(t,q,i,j,occ(i)*(1+occ(j)));
   }
   if((i/16)%2)for(int s=0;s<(int)a.size();s++){
    int j=a[s];
    if(j/16!=i/16-1||e(i)==e(j)||(s&&j==a[s-1]))continue;
    auto t=a;t.erase(t.begin()+s);t.erase(t.begin()+r); // descending order, anti larger
    emit(t,(i+j)%8,i,j,occ(i)*occ(j));
   }
  }
  if(extra&&m==base&&x+2<=C)for(int i=0;i<64;i++)if((i/16)%2==0)for(int p=0;p<8;p++){
   int j=i/16*16+16+(1-e(i))*8+p;
   auto t=a;t.push_back(i);t.push_back(j);
   emit(t,(16-i%8-p)%8,i,j,(1+occ(i))*(1+occ(j)));
  }
 }
}
void solve(){
 setup(); int n=D.size();vector<double>v(n,1.),u(n);
 double E=*min_element(D.begin(),D.end())-.5,lo=0,hi=0;
 int it;
 for(it=0;it<500;it++){
  fill(u.begin(),u.end(),0.);
  for(auto &q:edges){u[q.i]+=q.c*v[q.j];u[q.j]+=q.c*v[q.i];}
  double y=0,z=0;
  lo=1e9;hi=-1e9;
  for(int i=0;i<n;i++){
   y+=v[i]*(D[i]*v[i]-u[i]);z+=v[i]*v[i];
   double t=D[i]-u[i]/v[i];lo=min(lo,t);hi=max(hi,t);
  }
  E=min(y/z,*min_element(D.begin(),D.end())-.00001);
  if(hi-lo<.000005)break;
  double top=0;
  for(int i=0;i<n;i++){v[i]=max(1e-50,.2*v[i]+.8*u[i]/(D[i]-E));top=max(top,v[i]);}
  for(double&x:v)x/=top;
 }
 cerr<<C<<","<<J<<","<<extra<<","<<base<<","<<parity<<","<<K<<","<<n<<","<<edges.size()<<","<<it<<","<<setprecision(12)<<lo<<","<<hi<<","<<E<<endl;
 I h[]={C,J,extra,base,parity,K,n,llround(E*1e10)};
 cout.write((char*)h,sizeof(h));
 cout.write((char*)states.data(),sizeof(U)*n);
 cout.write((char*)v.data(),sizeof(double)*n);
}
int main(){
 ios::sync_with_stdio(false);
 while(cin>>C>>J>>d[0]>>d[1]){
  for(I&x:w)cin>>x;for(I&x:b)cin>>x;
  for(extra=0;extra<=1;extra++){
   base=0;parity=0;K=0;if(extra)solve();
   base=1;
   for(parity=0;parity<=1;parity++)for(K=0;K<=4;K++)solve();
   base=2;parity=1;for(K=0;K<=2;K+=2)solve();
  }
 }
}
