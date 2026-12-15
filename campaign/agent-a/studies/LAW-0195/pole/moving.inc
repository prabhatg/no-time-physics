// Form comparison with all photons paying a subadditive axial cost.
// Validate diagonal dominance after a positive diagonal similarity.
void moving(double x){
 vector<B> cap(L),M(L),div(L);
 B maxV;
 int P=L/4;
 for(int j=0;j<L;j++){
  cap[j]=B(706)*min(dist(j),P)*8/(1000*L);
  assert((j?om[j]:om[1]).l>cap[j].r);
  div[j]=sumres(j,-cap[j]);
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
}
