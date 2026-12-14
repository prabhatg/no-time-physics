// Extend every H^2 class modulo t^6. As for the ordered products,
// discard components that cannot feed the unique H^3 weight.
void lift(){
 set<W> s[6];
 s[0].insert(W{});
 for(int n=1;n<=5;n++)
    for(int i=1;i<=n;i++)
       for(auto &[u,x]:Aseries[i])for(W v:s[n-i])s[n].insert(add(u,v));
 ifstream f("h2.txt");
 for(int j=0;j<26;j++){
    Chain start,rem;
    axpy(start,readcol(f),{1});assert(!start.empty());
    delta(rem,start,1);cech(rem,start,1);assert(rem.empty());
    Blocks T[6];T[0]=split(start);assert(T[0].size()==1);
    W h=T[0].begin()->first;
    cout<<"H2 "<<j<<" possible orders";
    set<W> goal[6];
    for(int n=1;n<=5;n++)if(s[n].count(add(E,h,-1))){
       goal[n].insert(E);cout<<" "<<n;
    }
    cout<<endl;
    for(int n=5;n>1;n--)for(W w:goal[n])
      for(int i=1;i<n;i++)for(auto &[v,b]:Aseries[i]){
         W q=add(w,v,-1);
         if(s[n-i].count(add(q,h,-1)))goal[n-i].insert(q);
      }
    for(int n=1;n<=5;n++)if(!goal[n].empty()){
      Chain rhs,z;
      for(int i=1;i<=n;i++)
        for(auto &[u,a]:Aseries[i])for(auto &[v,b]:T[n-i]){
           if(!goal[n].count(add(u,v)))continue;
           cup(rhs,a,b,-1);cup(rhs,b,a,1);
        }
      for(auto &[k,v]:rhs)assert(goal[n].count(weight(k)));
      assert(residue(rhs).zero());assert(solve(rhs,z));
      delta(rhs,z,-1);cech(rhs,z,-1);assert(rhs.empty());
      T[n]=split(z);for(auto &[k,v]:T[n])assert(goal[n].count(k));
    }
 }
 cout<<"All 26 H2 classes lift through t^5."<<endl;
}
