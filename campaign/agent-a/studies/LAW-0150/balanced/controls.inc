// Explicit comparison against a cohomology representative of residue -1.
Chain generator;
void closed(const Chain &x){
 Chain r;delta(r,x,1);cech(r,x,1);assert(r.empty());
}
void remove_class(Chain& z,R r){
 for(auto &[k,v]:generator)put(z,k,v*r);
 assert(residue(z).zero());
}
void controls(){
 ifstream f("h3.txt");
 axpy(generator,readcol(f),{1});
 closed(generator);
 for(auto &[k,v]:generator)assert(weight(k)==E);
 R r=residue(generator);
 assert(r.a==-1 && r.b==0 && r.c==0);
 Shape op=ops[4];assert(op.name=="b00");
 auto apply=[&](Chain &x){
    Chain w;
    for(auto &[u,z]:split(x))for(auto &[k,v]:vary(op,z))put(w,k,v);
    return w;
 };
 Chain c,a,dc;
 axpy(c,A[16],{1});axpy(c,A[23],{1});
 axpy(a,A[16],{1});axpy(a,A[21],{3});axpy(a,A[24],{1});
 axpy(dc,A[23],{0,3,0}); // twice the change from dropping -X a23
 Chain ua=apply(a),uc=apply(c),udc=apply(dc);
 for(bool rev:{false,true}){
    Chain p,q,x,y;
    cup(p,rev?uc:c,rev?c:uc,1);
    cup(q,rev?ua:dc,rev?dc:ua,3);
    cup(q,rev?udc:a,rev?a:udc,1);
    R r=residue(p),s=residue(q)/2;
    cout<<"controls b00 rev "<<rev<<" a16+a23 ";print(r);
    cout<<" drop -X a23 at t^3 ";print(s);cout<<endl;
    assert(r.a==-4 && !r.b && !r.c);
    assert(!s.a && s.b==-12 && !s.c);
    closed(p);closed(q);
    remove_class(p,r);remove_class(q,s*2);
    assert(solve(p,x));assert(solve(q,y));
    delta(p,x,-1);cech(p,x,-1);assert(p.empty());
    delta(q,y,-1);cech(q,y,-1);assert(q.empty());
 }
}
