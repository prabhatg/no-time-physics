// Separated reservoirs, odd and even. Keep (0..3,0) and (0..1,1..2).
void cluster(int k,int l,double E){
 double D=w[k]+d[1]+w[l]+d[0];
 V a(L),b2(L*L),c(L*L*L),x(L),y(L*L),t(L*L),u(L*L*L);
 // odd-only a,b2,c. even-only x,y. mixed t(1,1), u(1,2)
 for(int it=0;;it++){
  assert(it<300);
  double err=0;
  auto set=[&](double &o,double v){err=max(err,abs(o-v));o=v;};
  for(int q=0;q<L;q++)for(int r=0;r<L;r++)for(int s=0;s<L;s++){
   set(c[B(q,r,s)],h*(F(k-q-r-s,s)*b2[A(q,r)]+F(k-q-r-s,r)*b2[A(q,s)]+F(k-q-r-s,q)*b2[A(r,s)])/
    (w[wrap(k-q-r-s)]+w[l]+2*d[0]+w[q]+w[r]+w[s]-E));
   set(u[B(q,r,s)],h*(F(l-r-s,s)*t[A(q,r)]+F(l-r-s,r)*t[A(q,s)]+F(k,-q)*y[A(r,s)])/
    (w[wrap(k-q)]+w[wrap(l-r-s)]+2*d[0]+w[q]+w[r]+w[s]-E));
  }
  for(int q=0;q<L;q++)for(int r=0;r<L;r++){
   double m=0,n=0,p=0;
   for(int s=0;s<L;s++){m+=F(k-q-r,-s)*c[B(q,r,s)];n+=F(k,-s)*u[B(s,q,r)];p+=F(l-r,-s)*u[B(q,r,s)];}
   double o=d[1]+d[0]+w[q]+w[r]-E;
   set(b2[A(q,r)],h*(F(k-q-r,r)*a[q]+F(k-q-r,q)*a[r]+m/L)/(w[wrap(k-q-r)]+w[l]+o));
   set(y[A(q,r)],h*(F(l-q-r,r)*x[q]+F(l-q-r,q)*x[r]+n/L)/(w[k]+w[wrap(l-q-r)]+o));
   set(t[A(q,r)],h*(F(l,-r)*a[q]+F(k,-q)*x[r]+p/L)/(w[wrap(k-q)]+w[wrap(l-r)]+o));
  }
  double sum=0;
  for(int q=0;q<L;q++){
   double m=0,n=0;
   for(int r=0;r<L;r++){m+=F(k-q,-r)*b2[A(q,r)]+F(l,-r)*t[A(q,r)];n+=F(l-q,-r)*y[A(q,r)]+F(k,-r)*t[A(r,q)];}
   set(a[q],h*(F(k,-q)+m/L)/(w[wrap(k-q)]+w[l]+w[q]+2*d[0]-E));
   set(x[q],h*(F(l,-q)+n/L)/(w[k]+w[wrap(l-q)]+w[q]+2*d[1]-E));
   sum+=F(k,-q)*a[q]+F(l,-q)*x[q];
  }
  double f=D-h*sum/L;
  if(err<1e-12 && abs(f-E)<1e-12)break;
  E+=.65*(f-E);
 }
 put(k);put(llround(E*S));dump({1});dump(a);dump(b2);dump(c);dump(x);dump(y);dump(t);dump(u);
}
