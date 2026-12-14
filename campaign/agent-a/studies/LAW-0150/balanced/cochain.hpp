// Whole series in Z[q]/(q^3-2) after rescaling t -> 12 t.
#include <bits/stdc++.h>
using namespace std;
using I = int64_t;
struct R {
 I a=0,b=0,c=0;
 bool zero() const {return !a&&!b&&!c;}
 R operator*(I m) const{return {a*m,b*m,c*m};}
 R operator/(I m) const{assert(m && a%m==0 && b%m==0 && c%m==0);return {a/m,b/m,c/m};}
 R operator*(R x) const{return {a*x.a+2*(b*x.c+c*x.b),a*x.b+b*x.a+2*c*x.c,a*x.c+b*x.b+c*x.a};}
 void inc(R x){a+=x.a;b+=x.b;c+=x.c;}
};
using Key=array<int8_t,13>; // src,dst,exterior, eight Laurent powers, two chart masks
struct Hash {
 size_t operator()(Key k) const{
    uint64_t a=0,b=0;
    memcpy(&a,k.data(),8);memcpy(&b,k.data()+8,5);
    a^=b*0x9e3779b97f4a7c15ULL;
    a^=a>>30; a*=0xbf58476d1ce4e5b9ULL;
    a^=a>>27; a*=0x94d049bb133111ebULL;
    return a^(a>>31);
 }
};
using Chain=unordered_map<Key,R,Hash>;
void put(Chain &out, Key k, R r) {
 if(r.zero())return;
 auto it=out.try_emplace(k,r);
 if(!it.second){it.first->second.inc(r); if(it.first->second.zero())out.erase(it.first);}
}
int pc(int x){return __builtin_popcount(x);}
int sg(int x){return x%2 ? -1:1;}
int first(int x){return x&-x;}
int last(int x){assert(x);return 1<<(31-__builtin_clz(x));}
int degree(int i){return (i>=10)-(i<2);}
int internal(Key k){return degree(k[1])-degree(k[0])-pc(k[2]);}
int wedge(int a,int b){
 int n=0;
 for(int i=0;i<3;i++)if(a&(1<<i))n+=pc(b&((1<<i)-1));
 return sg(n);
}
void bump(Key &k,int i,int n){
 int t=int(k[3+i])+n;assert(t>=-127 && t<=127);k[3+i]=t;
}
unordered_set<Key,Hash> needed;
void cup(Chain &out,const Chain& l,const Chain& r,int factor,bool restricted=false){
 vector<pair<Key,R>> rows[13][16][16];
 for(auto &[k,v]:l)rows[k[0]][last(k[11])][last(k[12])].push_back({k,v});
 for(auto &[b,w]:r){
    int cx=pc(b[11])-1,cy=pc(b[12])-1;
    for(auto &[a,v]:rows[b[1]][first(b[11])][first(b[12])]){
        if(a[2]&b[2])continue;
        int parity=(pc(a[12])-1)*cx + internal(a)*(cx+cy+pc(b[2]));
        Key k=a;k[0]=b[0]; k[2]|=b[2]; k[11]|=b[11]; k[12]|=b[12];
        if(restricted && (k[11]!=16-first(k[11])||k[12]!=16-first(k[12]))
                      && ((k[11]&(k[11]+1))||(k[12]&(k[12]+1))))continue;
        for(int i=0;i<8;i++)bump(k,i,b[3+i]);
        if(restricted&&!needed.count(k))continue;
        put(out,k,(v*w)*(factor*sg(parity)*wedge(b[2],a[2])));
    }
 }
}
struct Arrow{int s,d,m,c; vector<int> powers;};
vector<Arrow> maps;
void init(){
 maps={{0,10,1,-1,{}},{1,11,2,-1,{}},{0,12,4,-1,{}},{1,12,4,-1,{}}};
 for(int i=0;i<8;i++){
    maps.push_back({i/4,2+i,0,1,{i}});
    maps.push_back({2+i,10+i/4,0,1,{i,i}});
    if(i%4)maps.push_back({2+i,12,0,1,{i^4}});
 }
}
void delta(Chain &out,const Chain& z,int factor){
 for(auto &[k,val]:z){
    R r=val*(factor*sg(pc(k[11])+pc(k[12])));
    int m=k[2];
    for(int bit:{1,2,4})if(m&bit){
        for(int i=0;i<4;i++){
            Key a=k;a[2]^=bit;
            if(bit==4){if(!i)continue;bump(a,i,1);bump(a,i+4,1);}
            else bump(a,i+(bit==2?4:0),3);
            put(out,a,r*sg(pc(m&(bit-1))));
        }
    }
    for(const auto &f:maps){
        if(m&f.m)continue;
        if(k[1]==f.s){
            Key a=k; a[1]=f.d; a[2]|=f.m;
            for(int i:f.powers)bump(a,i,1);
            put(out,a,r*(f.c*sg(pc(m))*wedge(m,f.m)));
        }
        if(k[0]==f.d){
            Key a=k; a[0]=f.s; a[2]|=f.m;
            for(int i:f.powers)bump(a,i,1);
            put(out,a,r*(-f.c*sg(internal(k)*(1+pc(f.m)))*wedge(f.m,m)));
        }
    }
 }
}
void cech(Chain &out,const Chain &z,int factor){
 for(auto &[k,v]:z)for(int j:{11,12})for(int b=1;b<16;b*=2)if(!(b&k[j])){
    Key a=k;a[j]|=b;
    put(out,a,v*(factor*sg(pc(k[j]&(b-1))+(j==12?pc(k[11])-1:0))));
 }
}
int neg(Key k,int offset){
 int m=0; for(int j=0;j<4;j++)if(k[offset+j]<0)m|=1<<j;
 return m;
}
bool alternate=false;
int choose(int x){return x&&alternate?last(x):first(x);}
bool survives(int m,int a){return (m==15 && a==15)||(!m&&a==(alternate?8:1));}
void contract(const Chain &src,Chain &acc,Chain &proj,int sign){
 for(auto &[k,v]:src){
    int n=neg(k,3), b=choose(15^n);
    if((k[11]&b)&&k[11]!=b){
        Key a=k;a[11]^=b;
        put(acc,a,v*(sg(pc(k[11]&(b-1)))));
    }
    if(!survives(n,k[11]))continue;
    int h=neg(k,7);b=choose(15^h);
    if(survives(h,k[12])){
        Key a=k; a[11]=a[12]=0; put(proj,a,v*sign);
    }
    if((k[12]&b)&&k[12]!=b){
        Key a=k; a[12]^=b;
        R u=v*(sg(pc(k[11])-1+pc(k[12]&(b-1))));
        if(n==15)put(acc,a,u);
        else for(int i=1;i<16;i*=2){a[11]=i;put(acc,a,u);}
    }
 }
}
struct Entry{Key k;I n,d;};
using Column=vector<Entry>;
Column readcol(istream &f){
 int n;f>>n;assert(f && n>=0);Column v(n);
 for(auto &e:v){
    for(auto &x:e.k){int i;f>>i;assert(i>=-127&&i<=127);x=i;}
    f>>e.n>>e.d;assert(f&&e.d>0);
 }
 return v;
}
void axpy(Chain &out,const Column &v,R r){
 for(auto &e:v)put(out,e.k,(r*e.n)/e.d);
}
Column A[26];
vector<pair<Column,Column>> piv;
void readbasis(string path="basis.txt",bool reps=true){
 ifstream f(path);int n,m;f>>n>>m;assert(n==26&&m==342);
 for(auto &v:A){auto col=readcol(f);if(reps)v=move(col);}
 for(int i=0;i<m;i++){
    Column im=readcol(f),pre=readcol(f);
    assert(i==0||piv.back().first[0].k<im[0].k);
    piv.emplace_back(move(im),move(pre));
 }
}
bool solve(const Chain &rhs,Chain &z){
 Chain proj,tmp;
 for(int j=0;j<8;j++){
    Chain h;
    contract(j?tmp:rhs,h,proj,sg(j));
    if(h.empty())break;
    assert(j<7);
    tmp.clear();delta(tmp,h,1);
    for(auto &[k,r]:h)put(z,k,r*sg(j));
 }
 for(auto &[im,pre]:piv){
    auto it=proj.find(im[0].k);
    if(it==proj.end())continue;
    R c=it->second*(-1);
    axpy(proj,im,c);
    axpy(z,pre,c);
 }
 if(!proj.empty()){
    cout<<" nonpivot remainder "<<proj.size()<<endl;
    return false;
 }
 return true;
}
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
