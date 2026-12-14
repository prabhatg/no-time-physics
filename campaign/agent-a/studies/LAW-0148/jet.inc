int main(int argc,char **argv){
 init();readbasis();
 assert(argc==2);string mode=argv[1];
 assert(mode=="original"||mode=="raw"||mode=="transport"||mode=="rival");
 Chain U[7]; I p=1;
 ifstream freeFile(mode=="rival"?"rival.txt":"transport.txt");
 for(int n=1;n<=6;n++){
    p*=12;
    // Keep A1 and the full A2 fixed as chains, including the primitive.
    if(n==3&&(mode=="transport"||mode=="raw")){
        alternate=true;piv.clear();readbasis("alt.txt",false);
    }
    Chain rhs;
    for(int i=1;i<n;i++)cup(rhs,U[i],U[n-i],(mode=="rival"&&n>=4&&i<4&&n-i<4)?-275:-1);
    cout<<mode<<" degree "<<n<<" source "<<rhs.size()<<endl;
    if(n>=4)traces(rhs,-1,n);
    if(!solve(rhs,U[n])){assert(n==6 && mode=="raw");return 0;}
    auto plus=[&](int j,R r){axpy(U[n],A[j],r);};
    if(n==1){plus(16,{p});plus(21,{3*p});plus(24,{p});}
    if(n==2){
        plus(2,{0,3*p/2});plus(4,{0,3*p/2});
        plus(7,{0,0,-15*p/4});plus(17,{0,0,-3*p/2});
    }
    if(n==3)plus(23,{0,-3*p/2});
    if(n==4){if(mode=="rival")p*=275; plus(3,{18*p});plus(5,{10*p});plus(19,{14*p});}
    if(mode=="transport"&&n==4)for(int j=0;j<26;j++){
        I u;freeFile>>u;assert(freeFile);plus(j,{u});
    }
    if(mode=="rival"&&n>=2&&n<=4)for(int j=0;j<26;j++){
        R r;freeFile>>r.a>>r.b>>r.c;assert(freeFile);plus(j,r);
    }
    cout<<" cochain "<<U[n].size()<<flush;
    delta(rhs,U[n],-1);cech(rhs,U[n],-1);
    cout<<" residual "<<rhs.size()<<endl;
    assert(rhs.empty());
 }
 assert(mode!="raw");
 Chain partial;traces(partial,1,0);
 for(int i=1;i<7;i++)cup(partial,U[i],U[7-i],1,true);
 cout<<"degree 7 restricted support "<<partial.size()<<endl;
 traces(partial,1,7);
}
