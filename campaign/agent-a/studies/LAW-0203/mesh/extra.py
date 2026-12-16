from spin import *
def tick(x):
 a=(x*10**7).floor().unique_fmpz()
 assert a is not None
 return int(a)
for t in (2,4,8,16):
 for tower in (0,1):
  val=A(0)
  for b in [1,3]:
   for m,N in ([(1,64),(4,11)] if tower else [(4,4)]):
    def E(x):return (m+(t*t-A(m)/4)*(2+2*b/A(b*b+x).sqrt())).sqrt()
    val+=N*(2*E(2)-E(0)-E(4))/2
  assert val<0
  print('flux',t,tower,tick(val))
def iso(t,L,n):
 # Isotropically graded proper cells at fixed coordinate spacing.
 c=(A.pi()*n/L).cos()
 Q=4*t*t*(A.pi()*n/L).sin()**2
 def sn(i):return (A.pi()*i/L).sin()
 F=[4*t*t*sn(i)*sn(i) for i in range(L)]
 Z=[4*t*t*sn(l)*sn(l+n) for l in range(L)]
 extra=trace=Bi=Ai=A(0)
 for i in range(L//2+1):
  for j in range(i+1):
   mult=(1 if i==j else 2)*(1 if i%(L//2)==0 else 2)*(1 if j%(L//2)==0 else 2)
   h=F[i]+F[j];V=2*(F[i]-F[j])
   for l in range(L):
    k=(l+n)%L
    for m,w in [(A(1),5),(A(4),-8),(A(9),3),(A(1)/2,0),(A(2),0),(A(8),0)]:
     x=(m+h+F[l]).sqrt();y=(m+h+F[k]).sqrt()
     if w:
      W=h+Z[l]-3*(2*h+F[l]+F[k])/2
      Bi+=w*mult*(W*(1+Q/(4*x*y))/(x+y)+(h+F[l])/x+3*Q/(4*x))
      Ai+=w*mult*V*V*(x-y)*(x-y)*((x+y)**2+x*y)/(8*(x*y)**3*(x+y))
     else:
      xi=A(46)/3 if m<1 else A(131)/6 if m<8 else A(1)/3
      trace+=mult*xi*2/x
      extra+=mult*xi*4*(1+Q/(4*x*y))/(x+y)
 v=test(t,L,n,[A(1)/2,A(1),A(2),A(4),A(8)])
 p,r=[sum(v[i][u+j]*w for i,u,w in [(0,3,64),(1,0,64),(2,3,84),(3,0,11),(4,3,2)]) for j in (0,1)]
 p-=trace*t**3/L**3;r+=extra*t**3/L**3
 assert p<0
 print('isoSigned',t,L,n,tick(Ai*t**3/(L**3*Q)),tick(Bi/Ai))
 print('towerSpatial',t,L,n,tick(p),tick(r),tick(r/p))
for t in (2,4,8):
 for n in (1,2):iso(t,16,n)
