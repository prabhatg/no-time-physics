// Form comparison with all photons paying a subadditive axial cost.
// Validate diagonal dominance after a positive diagonal similarity.
void moving(double x,B keep,B test){
 vector<B> cap(L),M(L),div(L);
 B maxV;
 int P=L/4;
 for(int j=0;j<L;j++){
  cap[j]=B(706)*min(dist(j),P)*8/(1000*L);
  assert(low[j].l>(cap[j]+keep).r);
  div[j]=sumres(j,-cap[j]-keep);
  for(int i=0;i<L;i++)M[i]=M[i]+sq(J[j][i])*div[j];
  maxV=maxV+A[j];
 }
 int near=0;
 vector<vector<double>> C(L,vector<double>(L));
 for(int R=0;R<L;R++){
  B h=cap[m(P-R)]-x;
  bool done=true;
  for(int i=0;i<L;i++){
   int z=m(R-i);
   if((w[i]+w[z]+h-2*(M[i]+M[z])-maxV).l<=0)done=false;
  }
  if(done)continue;
  near++;
  vector<double> d(L),v(L),u(L);
  for(int i=0;i<L;i++){
   int z=m(R-i);
   d[i]=(w[i]+w[z]+h-M[i]-M[z]).l;
   assert(d[i]>0);
   v[i]=1/d[i];
   for(int l=0;l<L;l++){
    int j=m(l-i),a=m(-j);
    B V=A[j]-div[j]*J[j][l]*J[j][z]-div[a]*J[a][i]*J[a][m(R-l)];
    C[i][l]=max(abs(V.l),abs(V.r));
   }
  }
  for(int n=0;n<22;n++){
   for(int i=0;i<L;i++)u[i]=inner_product(C[i].begin(),C[i].end(),v.begin(),1.)/d[i];
   v.swap(u);
  }
  for(int i=0;i<L;i++){
   assert(v[i]>0);
   B r=B(d[i])*v[i];
   for(int l=0;l<L;l++)r=r-B(C[i][l])*v[l];
   assert(r.l>0);
  }
 }
 cerr<<"Moving lower "<<x<<" full comparisons "<<near<<endl;
 // H_R - Gram >= x - c(P-R), as certified above.
 assert((x+2*keep-test).l>0);
 double penalty=up(maxV.r+4*max_element(M.begin(),M.end(),[](B a,B b){return a.r<b.r;})->r);
 vector<vector<B>> S(L,vector<B>(L));
 for(int i=0;i<L;i++)for(int l=0;l<L;l++)
  S[i][l]=(i==l?w[i]+w[m(P-i)]-test:B(0))-A[m(i-l)];
 for(int j=0;j<L;j++){
  assert((low[j]-cap[j]+x-test).l>0);
  B soft;
  vector<Mode> hard;
  for(auto &v:modes[j]){
   if((v.o-cap[j]).l<.14)soft=soft+v.g/(v.o-cap[j]+x-test);
   else hard.push_back(v);
  }
  for(int i=0;i<L;i++){
   int l=m(i+j),s=m(P-i);
   B d=w[i]+w[m(P-j-i)]-test-penalty;
   double r=0;
   for(auto &v:hard){
    assert(v.o.l+d.l>1e-5);
    r+=v.g.r/(v.o.l+d.l);
   }
   B f=up(soft.r+up(r*1.00000000001));
   S[i][i]=S[i][i]-f*sq(J[j][s]);
   S[l][l]=S[l][l]-f*sq(J[j][l]);
   S[i][l]=S[i][l]+f*J[j][s]*J[j][l];
   S[l][i]=S[l][i]+f*J[j][s]*J[j][l];
  }
 }
 // Comparison by symmetric absolute row sums after positive scaling.
 vector<double> v(L,1),y(L);
 for(int i=0;i<L;i++){
  assert(S[i][i].l>0);
  for(int j=0;j<L;j++)C[i][j]=i==j?0:max(abs(S[i][j].l),abs(S[i][j].r));
 }
 for(int k=0;k<50;k++){
  for(int i=0;i<L;i++)y[i]=inner_product(C[i].begin(),C[i].end(),v.begin(),1.)/S[i][i].l;
  v.swap(y);
 }
 for(int i=0;i<L;i++){
  B r=S[i][i]*v[i];assert(v[i]>0);
  for(int l=0;l<L;l++)r=r-C[i][l]*v[l];
  assert(r.l>0);
 }
 cerr<<"improved moving "<<test.l<<endl;
}
