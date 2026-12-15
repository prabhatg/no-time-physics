// Exact LDL^T straight-line program. Upper entries are Schur registers.
// After use, column k is represented by D_k and retained L_ik below it.
// Each register denotes a rational by its expression in the input.
// Evaluate signs by enclosing each expression in multiples of 2^-192.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
using Z=mpz_class;
constexpr unsigned bits=192;
struct Box { Z lo,hi; };
Z floorQ(const Z& x,const Z& d){
    Z y; mpz_fdiv_q(y.get_mpz_t(),x.get_mpz_t(),d.get_mpz_t()); return y;
}
Box divpos(const Box& x,const Box& d){
    return {floorQ(x.lo<<bits,x.lo>=0?d.hi:d.lo),
           -floorQ((-x.hi)<<bits,x.hi>=0?d.lo:d.hi)};
}
void subtract(Box& a,const Box& x,const Box& y){
    static Z l,h,t;
    if(x.lo>=0){
        l=(y.lo>=0?x.lo:x.hi)*y.lo; h=(y.hi<=0?x.lo:x.hi)*y.hi;
    } else if(x.hi<=0) {
        l=(y.hi>=0?x.lo:x.hi)*y.hi; h=(y.lo<=0?x.lo:x.hi)*y.lo;
    } else {
        l=x.lo*y.hi; t=x.hi*y.lo; if(t<l)l=t;
        h=x.lo*y.lo; t=x.hi*y.hi; if(t>h)h=t;
    }
    // GMP signed right shift floors. Add floor(-high), subtract floor(low).
    a.lo+=(-h)>>bits; a.hi-=l>>bits;
    assert(a.lo<=a.hi);
}
int main(){
    int n; std::cin>>n; assert(n>0);
    std::vector<Z> d(n);
    std::vector<Box> m(n*n);
    for(auto& a:d){std::cin>>a;assert(a>0);}
    for(int i=0;i<n;i++) for(int j=i;j<n;j++){
        Z a; std::cin>>a; assert(std::cin);
        m[i*n+j]={floorQ(a<<bits,d[i]*d[j]),-floorQ((-a)<<bits,d[i]*d[j])};
    }
    for(int k=0;k<n;k++){
        auto col=m.data()+k*n;
        assert(col[k].lo>0);
        for(int i=k+1;i<n;i++){
            auto &l=m[i*n+k];
            l=divpos(col[i],col[k]);
            for(int j=i;j<n;j++) subtract(m[i*n+j],l,col[j]);
        }
    }
    std::cout<<n<<" pivots verified\n";
}
