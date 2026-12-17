B root(B a){assert(a.l>0);return B(dn(sqrt(a.l)),up(sqrt(a.r)));}
void pairTrial(int p,double top){
 int P=p*2;
 vector<B> u(L),amp(L),G(L),O(L);
 B norm,ray,cloud,bonus,two,n2;
 vector<vector<B>> X(L,vector<B>(L));
 for(int i=0;i<=L/2;i++){
  long long j;cin>>j;assert(cin&&abs(j)<1000000000);
  if(i<L/2)u[m(p+i)]=u[m(p-i)]=B(j)/1e8;
 }
 for(int i=0;i<L;i++){
  norm=norm+sq(u[i]);ray=ray+sq(u[i])*(w[i]+w[m(P-i)]-top);
  for(int l=0;l<L;l++)ray=ray-u[i]*u[l]*A[m(i-l)];
 }
 for(int j=0;j<L;j++){
  B center=w[m(p-j)]+w[p]-top-Umin;
  B W,F,H;
  vector<B> weights;
  for(auto &t:modes[j]){
   B q=t.g/(t.o+center);
   W=W+q/(t.o+center);F=F+q;H=H+t.o*q/(t.o+center);
   weights.push_back(q);
  }
  G[j]=F/root(W);O[j]=H/W;
  for(int i=0;i<L;i++){
   B z=J[j][m(i+j)]*u[m(i+j)]-J[j][m(P-i)]*u[i];
   B delta=w[i]+w[m(P-j-i)]-top-Umin;
   B R;ray=ray-sq(z)*sumres(j,delta,&R);cloud=cloud+sq(z)*R;
   double l=0,r=0;
   for(size_t k=0;k<weights.size();k++){
    B o=modes[j][k].o;
    l+=weights[k].l/(o.r+delta.r);
    r+=weights[k].r/(o.l+delta.l);
   }
   X[j][i]=z*B(dn(l*.99999999999),up(r*1.00000000001))/root(W);
  }
 }
 // Project the attraction onto the wave packet and short separations
 for(int r=0;r<=20;r++){
  B V=-Umin,S;
  for(int j=0;j<L;j++)V=V+A[j]*co[(r*j)%L];
  if(V.l<=0)continue;
  for(int j=0;j<L;j++){
   B re,im;
   for(int i=0;i<L;i++){
    re=re+co[(i*r)%L]*X[j][i];
    im=im+co[m((i*r)%L-L/4)]*X[j][i];
   }
   S=S+sq(re)+sq(im);
  }
  bonus=bonus+(r?2:1)*S*V/L;
 }
 cerr<<"trial "<<p<<" ray "<<(ray/norm).r<<" cloud "<<(cloud/norm).r<<" coul "<<(bonus/norm).l<<endl;
 // Distinct axial labels. Four peaks indexed by the two emission histories.
 int radius=L/64;
 for(int j=0;j<L;j++)for(int k=0;k<j;k++){
  int centers[4]={p,m(p-j),m(p-k),m(p-j-k)};
  for(int a=0;a<4;a++)for(int t=-radius;t<=radius;t++){
   int i=m(centers[a]+t),s=m(P-j-k-i);
   if(i>s)continue;
   bool seen=false;
   for(int b=0;b<a;b++)if(dist(i-centers[b])<=radius)seen=true;
   if(seen)continue;
   B z=G[k]*(J[k][m(i+k)]*X[j][m(i+k)]-J[k][m(s+k)]*X[j][i])
      +G[j]*(J[j][m(i+j)]*X[k][m(i+j)]-J[j][m(s+j)]*X[k][i]);
   B cost=w[i]+w[s]+O[j]+O[k]-Umin-top;
   B gain=(i==s?1:2)*sq(z)/cost;
   two=two+gain;n2=n2+gain/cost;
  }
 }
 B improvement=(bonus+two-ray)/(norm+cloud+n2);
 assert(improvement.l>0);
 cerr<<"gain2 "<<(two/norm).l<<" cloud2 "<<(n2/norm).r<<" ceiling "<<(top-improvement).r<<endl;
 send(top-improvement);send(bonus/norm);send(two/norm);send(cloud/norm);send(n2/norm);cout<<endl;
}
