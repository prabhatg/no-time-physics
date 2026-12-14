#define main full_main
#include "shape.cpp"
#undef main
void verify(Chain &a,Chain &x){
 assert(residue(a).zero());
 assert(solve(a,x));
 delta(a,x,-1);cech(a,x,-1);assert(a.empty());
}
int main(){
 init();readbasis();setup();
 ifstream f("jet.txt"),g("shift.txt");
 Chain a,b,c,d,h;
 auto freecol=[&](ifstream& input,Chain &q){
   for(int i=0;i<26;i++){I v;input>>v;assert(input);if(v)axpy(q,A[i],{v});}
 };
 freecol(f,a);cup(h,a,a,-1);verify(h,b);freecol(f,b);
 freecol(g,c);
 cup(h,a,c,-55);cup(h,c,a,-55);verify(h,d);freecol(g,d);
 top();
 for(int i=0;i<13;i++){
    Key k={(int8_t)i,(int8_t)i,7,-1,-1,-1,-1,-1,-1,-1,-1,15,15};
    needed.insert(k);
 }
 for(auto op:ops){
    auto apply=[&](Chain &q){
      Chain res;
      for(auto &[wt,y]:split(q))
        for(auto &[k,v]:vary(op,y))put(res,k,v);
      return res;
    };
    auto ua=apply(a),ub=apply(b),uc=apply(c),ud=apply(d);
    for(bool rev:{false,true}){
      Chain s1,s3,h;
      auto term=[&](Chain &p,Chain &q,int n,bool last=false){
          cup(h,rev?q:p,rev?p:q,n,last);
      };
      term(a,ua,1);verify(h,s1);
      term(c,ua,3);term(a,uc,1);verify(h,s3);
      term(d,ua,4,true);term(a,ud,1,true);
      term(c,ub,165,true);term(b,uc,110,true);
      cup(h,c,s1,-55,true);cup(h,s1,c,55,true);
      cup(h,a,s3,-55,true);cup(h,s3,a,55,true);
      R r=residue(h);
      cout<<op.name<<" rev "<<rev<<" shift ";print(r);cout<<endl;
      assert(!r.b && !r.c);
      assert(r.a==(op.name=="b00"?25LL*24*36*36*36*36*36:0LL));
    }
 }
}
