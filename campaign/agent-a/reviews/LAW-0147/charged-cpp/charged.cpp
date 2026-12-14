// Exact C++ replay of the order-three L pivot. Input: the shared End basis only.
// Run with assertions and signed-overflow checking, as in replay.sh.
#include "cochain.hpp"
#ifdef NDEBUG
#error Assertions required
#endif

// Q[q]/(q^3-2). Norm and adjugate implement field inversion.
struct F {
    R r;
    I d;
    F(R z={},I h=1):r(z),d(h){
        assert(h);
        auto g=gcd(gcd(z.a,z.b),gcd(z.c,h))*(h<0?-1:1);
        r=r/g;d/=g;
    }
    bool nz()const{return !r.zero();}
    F operator+(F x) const{
        R w=r*x.d;w.inc(x.r*d);return {w,d*x.d};
    }
    F operator-(F x) const{return *this+F(x.r*(-1),x.d);}
    F operator*(F x) const{return {r*x.r,d*x.d};}
    F inv()const{
        auto [a,b,c]=r;
        R u{a*a-2*b*c,2*c*c-a*b,b*b-a*c};
        R v=u*r;assert(!v.b&&!v.c&&v.a);
        return {u*d,v.a};
    }
};
ostream& operator<<(ostream& o,F x){
    return o<<"("<<x.r.a<<","<<x.r.b<<","<<x.r.c<<")/"<<x.d;
}
using Mat=vector<vector<F>>;
using Ids=vector<int>;
Mat matrix(int m,int n){return Mat(m,vector<F>(n));}
Ids rankCols(Mat v){
    int h=v.size(),w=v[0].size();
    Ids pivots;
    for(int j=0;j<w;j++){
        int r=pivots.size(),i=r;
        while(i<h&&!v[i][j].nz())i++;
        if(i==h)continue;
        pivots.push_back(j);
        swap(v[i],v[r]);
        F a=v[r][j].inv();
        for(i=r+1;i<h;i++)if(v[i][j].nz()){
            F c=v[i][j]*a;
            for(int l=j;l<w;l++)v[i][l]=v[i][l]-c*v[r][l];
        }
    }
    return pivots;
}

// Generate charged ambient columns independently. Negative top cohomology
// monomials use one inverse power per coordinate before distributing surplus.
using Powers=array<int,4>;
vector<Powers> line(int d){
    vector<Powers> terms;
    if(-4<d&&d<0)return terms;
    int s=d<0?-4-d:d;
    for(int a=s;a>=0;a--)for(int b=s-a;b>=0;b--)for(int c=s-a-b;c>=0;c--){
        Powers x={a,b,c,s-a-b-c};
        if(d<0)for(int &v:x)v=-1-v;
        terms.push_back(x);
    }
    return terms;
}
map<int,vector<Key>> basis;
void generate(){
    for(int j=0;j<13;j++)for(int k=0;k<8;k++){
        int x=(j>=2&&j<=5)+3*(j==10)+(j==12)-3*(k&1)-(k>>2);
        int y=(j>=6&&j<=9)+3*(j==11)+(j==12)-3*((k>>1)&1)-(k>>2);
        for(auto p:line(x))for(auto q:line(y)){
            Key u={};u[0]=-1;u[1]=j;u[2]=k;
            for(int i=0;i<4;i++){u[i+3]=p[i];u[i+7]=q[i];}
            basis[degree(j)-pc(k)+3*(x<0)+3*(y<0)].push_back(u);
        }
    }
    assert(basis[0].size()==35&&basis[1].size()==64&&basis[2].size()==22);
}
int sector(Key u){
    int j=u[1];
    return (u[5]-u[6]-u[9]+u[10]-(j==4)+(j==5)+(j==8)-(j==9)+60)%3;
}
Ids masks(int r){assert(r==15||!r);return r?Ids{15}:Ids{1,2,4,8};}
Chain include(Key k){
    Chain v;
    for(int a:masks(neg(k,3)))for(int b:masks(neg(k,7))){
        k[11]=a;k[12]=b;put(v,k,{1});
    }
    return v;
}

// Column transfer, including the internal differential after each contraction.
Chain transfer(Chain src,Chain &lift){
    Chain proj;
    for(int i=0;i<=7;i++){
        Chain h;contract(src,h,proj,sg(i));
        if(h.empty())return proj;
        for(auto &[u,r]:h)put(lift,u,r*(-sg(i)));
        src.clear();delta(src,h,1);
    }
    throw logic_error("contraction failed to terminate");
}
Chain origin(Key k,Chain &lift){
    lift=include(k);Chain src;delta(src,lift,1);
    return transfer(move(src),lift);
}
void record(Mat &d,int j,const Chain &col,int target,I scale){
    for(auto &[u,r]:col){
        auto &rows=basis.at(target);
        int i=find(rows.begin(),rows.end(),u)-rows.begin();
        assert(i<int(rows.size())&&sector(u)==sector(basis.at(target-1)[j]));
        d[i][j]=F(r,scale);
    }
}

using Jet=array<Chain,4>;
Jet bundle(int mode){
    alternate=false; // Hold the specified bundle splitting fixed.
    Jet u;I p=1;
    for(int n=1;n<=3;n++){
        p*=12;
        Chain s;
        for(int j=1;j<n;j++)cup(s,u[j],u[n-j],-1);
        assert(solve(s,u[n]));
        auto plus=[&](int i,R r){axpy(u[n],A[i],r);};
        if(n==1){plus(16,{p});plus(21,{3*p});plus(24,{p});}
        if(n==2&&mode){
            if(mode!=3){plus(2,{0,3*p/2});plus(4,{0,3*p/2});}
            if(mode!=4){plus(7,{0,0,-15*p/4});plus(17,{0,0,-3*p/2});}
        }
        if(n==3&&mode==2)plus(23,{0,-3*p/2});
        delta(s,u[n],-1);cech(s,u[n],-1);assert(s.empty());
    }
    return u;
}
using Series=array<Mat,4>;
Series charged(const Jet &u,bool lastVertex,Ids &keep){
    alternate=lastVertex;
    Series d;
    for(auto &a:d)a=matrix(22,64);
    Mat prev=matrix(64,35);
    for(int j=0;j<35;j++){Chain l;record(prev,j,origin(basis[0][j],l),1,1);}
    for(int j=0;j<64;j++){
        Jet v;
        record(d[0],j,origin(basis[1][j],v[0]),2,1);
        I p=1;
        for(int n=1;n<=3;n++){
            p*=12;
            Chain source;
            for(int i=1;i<=n;i++)cup(source,u[i],v[n-i],1);
            record(d[n],j,transfer(move(source),v[n]),2,p);
        }
    }
    Mat tr=matrix(35,64);
    for(int j=0;j<35;j++)for(int k=0;k<64;k++)tr[j][k]=prev[k][j];
    for(int i=0;i<22;i++)for(int j=0;j<35;j++){
        F a;for(int k=0;k<64;k++)a=a+d[0][i][k]*tr[j][k];
        assert(!a.nz());
    }
    Ids kill=rankCols(tr),pivots=rankCols(d[0]);
    assert(kill.size()==33&&pivots.size()==8);
    for(int i=0;i<64;i++)if(!count(kill.begin(),kill.end(),i))keep.push_back(i);
    for(int k:pivots)assert(count(keep.begin(),keep.end(),k));
    return d;
}
int blockRank(const Series &d,const Ids &rows,const Ids &cols,int n){
    int nr=rows.size(),nc=cols.size();
    Mat z=matrix(nr*n,nc*n);
    for(int a=0;a<n;a++)for(int b=0;b<=a;b++)
        for(int i=0;i<nr;i++)for(int j=0;j<nc;j++)
            z[nr*a+i][nc*b+j]=d[a-b][rows[i]][cols[j]];
    return rankCols(move(z)).size();
}

// Eliminate one scalar series pivot at a time. Degrees here refer to the
// unshifted series. Remaining entries vanish below the current order k.
void eliminate(Series &d,Series &ops,Ids &rows,Ids &cols,int k,int i,int j){
    F inv=d[k][i][j].inv();
    for(int b:cols)if(b!=j){
        array<F,4> mult;
        for(int n=k;n<=3;n++){
            F m=d[n][i][b];
            for(int l=k;l<n;l++)m=m-mult[l-k]*d[k+n-l][i][j];
            mult[n-k]=m*inv;
            for(int a:rows)for(int l=k;l<=n;l++)
                d[n][a][b]=d[n][a][b]-mult[l-k]*d[k+n-l][a][j];
            assert(!d[n][i][b].nz());
        }
        for(int n=0;n<=3;n++)for(int l=0;l<=min(n,3-k);l++)
           for(int a=0;a<64;a++)ops[n][a][b]=ops[n][a][b]-mult[l]*ops[n-l][a][j];
    }
    rows.erase(find(rows.begin(),rows.end(),i));
    cols.erase(find(cols.begin(),cols.end(),j));
}
// Follow the surviving ambient column back to unreduced cochains.
// First terms must be cycles. At order three require equality as Laurent
// cochains with the lifted target, including all internal corrections.
void witness(const Jet &u,const Series &ops,int mode){
    I den=1,p=1;
    for(int n=0;n<4;n++)for(int i=0;i<64;i++)den=lcm(den,ops[n][i][52].d);
    Jet v;
    cout<<"column 52 input";
    for(int n=0;n<4;n++){
        if(n)p*=12;
        for(int i=0;i<64;i++){
            auto c=ops[n][i][52];
            if(!c.nz())continue;
            cout<<" t^"<<n<<"*e"<<i<<"*"<<c;
            for(auto &[k,r]:include(basis[1][i]))put(v[n],k,r*c.r*(p*(den/c.d)));
        }
        Chain s;
        delta(s,v[n],1);
        for(int j=1;j<=n;j++)cup(s,u[j],v[n-j],1);
        Chain out=transfer(move(s),v[n]);
        Chain residual;
        cech(residual,v[n],1);delta(residual,v[n],1);
        for(int j=1;j<=n;j++)cup(residual,u[j],v[n-j],1);
        if(n==3&&mode!=0&&mode!=3){
            Chain target;assert(origin(basis[2][10],target).empty());
            R scale={0,-3*p*den};
            put(out,basis[2][10],scale);
            for(auto &[k,r]:target)put(residual,k,r*scale);
        }
        assert(out.empty()&&residual.empty());
    }
    cout<<" residual through t^3 = "<<((mode!=0&&mode!=3)?"3*q*t^3*lift(e10)":"0")<<endl;
}
void audit(const Jet &u,const Series &d,Ids keep,int sectorId,int mode){
    Ids rows,cols,all;
    for(int i=0;i<22;i++)if(sector(basis[2][i])==sectorId)rows.push_back(i);
    for(int j=0;j<64;j++)if(sector(basis[1][j])==sectorId){
        all.push_back(j);if(count(keep.begin(),keep.end(),j))cols.push_back(j);
    }
    Ids ranks;
    for(int n=1;n<=4;n++){
        int r=blockRank(d,rows,all,n);
        assert(r==blockRank(d,rows,cols,n));ranks.push_back(r);
    }
    cout<<"sector "<<sectorId<<" Toeplitz";
    for(int r:ranks)cout<<" "<<r;
    cout<<"\n";
    Series a=d,ops;
    for(auto &z:ops)z=matrix(64,64);
    for(int i=0;i<64;i++)ops[0][i][i]=F({1});
    int total=0,units=0,block=0;
    for(int k=0;k<=3;k++){
        int added=0;
        for(;;){
            int i=-1,j=-1;
            for(int c:cols){
                for(int r:rows)if(a[k][r][c].nz()){i=r;j=c;break;}
                if(i>=0)break;
            }
            if(i<0)break;
            if(k>=2)cout<<"order "<<k<<" row "<<i<<" col "<<j<<" pivot "<<a[k][i][j]<<"\n";
            if(sectorId==0&&k==3){
                assert(i==10&&j==52&&!(a[k][i][j]-F({0,3})).nz());
                for(int n=0;n<4;n++)for(int s=0;s<64;s++){
                    F expect({(n==0&&s==52)||(n==1&&s==1)});
                    assert(!(ops[n][s][52]-expect).nz());
                }
            }
            eliminate(a,ops,rows,cols,k,i,j);
            added++;
        }
        if(k==0)units=added;
        total+=added;block+=total;assert(ranks[k]==block);
    }
    cout<<"positive pivots "<<total-units<<"\n";
    if(sectorId)assert(ranks==Ids({2,6,10,14}));
    if(!sectorId&&(mode==1||mode==2))assert(ranks==Ids({4,9,16,24}));
    if(!sectorId&&mode==0)assert(ranks==Ids({4,9,15,21}));
    if(!sectorId&&mode==3)assert(ranks==Ids({4,9,16,23}));
    if(!sectorId&&mode==4)assert(ranks==Ids({4,9,15,22}));
    if(!sectorId){
        Series input;
        for(auto &m:input)m=matrix(64,64);
        input[0][52][52]=F({1});input[1][1][52]=F({1});
        witness(u,input,mode);
    }
}
int main(){
    init();readbasis();generate();
    cout<<"entries (a,b,c)/d mean (a+b*q+c*q^2)/d with q^3=2\n";
    for(int mode:{0,1,2,3,4}){
        Jet u=bundle(mode);
        for(bool lastVertex:{false,true}){
            cout<<"mode "<<mode<<" vertex "<<(lastVertex?"last":"first")<<endl;
            Ids keep;
            Series d=charged(u,lastVertex,keep);
            for(int k:{0,2,1})audit(u,d,keep,k,mode);
        }
    }
}
