// At rest, opposite velocities and charges make the two emission terms add.
void rest(const vector<B>& M, double x,B b){
 vector<double> u,t;
 for(int i=0;i<L;i++){
  t.push_back((2*w[i]-4*M[i]-x).l);
  u.push_back(A[i].r);
 }
 sort(t.begin(),t.end());
 sort(u.rbegin(),u.rend());
 auto rho=[&](double y){
  double r=0;
  for(int i=0;i<L;i++){assert(t[i]+y>0);r=up(r+up(u[i]/dn(t[i]+y)));}
  if(r>=1)cerr<<"rho "<<y<<" "<<r<<endl;assert(r<1);
  return r;
 };
 rho((2*b).l);
 vector<vector<B>> S(L,vector<B>(L));
 for(int i=0;i<L;i++)for(int j=0;j<L;j++)
   S[i][j]=B(i==j?1:0)*(2*w[i]-x)-A[m(i-j)];
 map<double,double> table;
 for(int j=0;j<L;j++){
  vector<double> g,omlow;
  for(auto &v:modes[j]){
   if(mass && !j && &v==&modes[0].front()){
    assert(v.o.r<ot[1].l);
    for(int i=0;i<L;i++) S[i][i]=S[i][i]-4*sq(J[0][i])*v.g/v.o;
    continue;
   }
   double k=v.o.l<.125?v.o.l:floor(v.o.l*1024)/1024;
   if(!table.count(k))table[k]=rho(k);
   g.push_back(up(v.g.r/dn(1-table[k])));
   omlow.push_back(v.o.l);
  }
  for(int i=0;i<L;i++){
   int p=m(i-j);
   double D=(w[i]+w[p]-2*(M[i]+M[p])-x).l;
   double f=0;
   for(size_t k=0;k<g.size();k++){
    assert(omlow[k]+D>1e-6&&omlow[k]+D<32);
    f+=g[k]/(omlow[k]+D);
   }
   B a=(sq(J[j][i])*up(f*1.00000000001)).r;
   S[i][i]=S[i][i]-a; S[p][p]=S[p][p]-a;
   S[i][p]=S[i][p]-a; S[p][i]=S[p][i]-a;
  }
 }
 // Floating Cholesky only proposes a multiplier. Check S v > 0.
 vector<vector<double>> T(L,vector<double>(L));
 vector<double> v(L,1);
 for(int i=0;i<L;i++){
  for(int j=0;j<=i;j++){
   double z=S[i][j].l;
   for(int k=0;k<j;k++)z-=T[i][k]*T[j][k];
   T[i][j]=i==j?sqrt(z):z/T[j][j];
  }
  for(int j=0;j<i;j++)v[i]-=v[j]*T[i][j];
  v[i]/=T[i][i];
 }
 for(int i=L-1;i>=0;i--){
  for(int j=i+1;j<L;j++)v[i]-=v[j]*T[j][i];
  v[i]/=T[i][i];assert(v[i]>0);
 }
 for(int i=0;i<L;i++){
  B out;
  for(int j=0;j<L;j++){
   if(i!=j)assert(S[i][j].r<0);
   out=out+S[i][j]*v[j];
  }
  assert(out.l>0);
 }
 cerr<<"rest lower OK "<<x<<endl;
}
