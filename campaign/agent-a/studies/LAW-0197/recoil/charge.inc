// Share the two-photon reserve by the weights d_h, d_j.
constexpr int K=72;
int bucket(double x){
 assert(x>0 && x<12);
 return max(0, int(4*log2(x))+56);
}
struct Group {B div;double cap=0,lo=99;};
B line(int p0,double lb,double ub){
 B step=B(8)/L,v=p0?B(706)/1000:B(0),b=step*(p0?B(18)/100:B(20)/100);
 vector<B> M(L),cost(L),base(L),target(L);
 vector<array<Group,K>> bins(L);
 for(int h=0;h<L;h++){
  cost[h]=v*min(dist(h),L/4)*step+b;
  assert(low[h].l>cost[h].r);
  B F=sumres(h,-cost[h]);
  for(int i=0;i<L;i++)M[i]=M[i]+sq(J[h][i])*F;
 }
 double margin=100;
 for(int i=0;i<L;i++){
  base[i]=w[i]-M[i];target[i]=lb+v*step*(min(dist(i),L/4)-p0);
  margin=min(margin,(base[i]+2*b-target[i]).l);
 }
 cerr<<"charge margin "<<margin<<endl;
 assert(margin>0);
 double star=100,old=100;int count=0;
 for(int i=0;i<L;i++){
  B x=target[i];
  bool skip=(base[i]-x).l>0;
  if(skip&&margin<=b.r)for(int j=0;j<L;j++)if((base[m(i-j)]+cost[j]-x).l<=0){skip=false;break;}
  if(skip)continue;
  B f=w[i]-x;bool easy=true;
  for(int j=0;j<L;j++){
   int p=m(i-j); B q=base[p]-x;
   if((q+low[j]).l<=0){easy=false;break;}
   f=f-sq(J[j][i])*sumres(j,q);
  }
  old=min(old,easy?f.l:-1.);
  if(easy&&f.l>0){star=min(star,f.l);continue;}
  count++;
  vector<B> slope(L);
  for(int h=0;h<L;h++){
   bins[h]={};
   slope[h]=w[i]-w[m(i-h)];
   for(auto &t:modes[h]){
    B d=t.o-slope[h];assert(d.l>0);
    auto &z=bins[h][bucket(d.r)];
    z.cap=max(z.cap,d.r);z.lo=min(z.lo,d.l);z.div=z.div+t.g/d;
   }
  }
  f=w[i]-x;
  for(int j=0;j<L;j++){
   int p=m(i-j);
   array<double,K> loss{};
   for(int h=0;h<L;h++){
    B add=base[m(p-h)]-x+slope[h]+slope[j];

    double j2=sq(J[h][p]).r;
    for(auto &t:bins[h])if(t.cap){
     double a=j2*t.div.r;
     for(int k=0;k<K;k++)if(bins[j][k].cap){
      double u=add.l>0?up(t.cap+bins[j][k].cap):dn(t.lo+bins[j][k].lo);
      assert(u+add.l>1e-6);
      loss[k]+=a*(u/(u+add.l));
     }
    }
   }
   array<B,K> shift;
   for(int k=0;k<K;k++)shift[k]=w[p]-x-up(loss[k]*1.0000000001);
   double sum=0;
   for(auto &t:modes[j]){
    int k=bucket((t.o-slope[j]).r);
    B d=t.o+shift[k];assert(d.l>1e-6);
    sum+=t.g.r/d.l;
   }
   f=f-sq(J[j][i])*up(sum*1.00000000001);
  }
  cerr<<"dynamic "<<i<<" "<<f.l<<endl;
  star=min(star,f.l);
 }
 B f=w[p0]-ub;
 for(int j=0;j<L;j++)f=f-sq(J[j][p0])*sumres(j,w[m(p0-j)]-ub);
 cerr<<"p "<<p0<<" old "<<old<<" lower "<<star<<" upper "<<f.r<<" refined "<<count<<endl;
 return B(min(star,-f.r));
}
