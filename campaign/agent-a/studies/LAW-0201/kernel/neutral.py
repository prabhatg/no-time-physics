from integrals import *
def B(L,j,q):return integral(L,j,q)/(16*A.pi()**2)
print('L,j,P,m,cost,bzero,edge,shifted,driveLo,driveHi,kL,regulator')
for j in [5,6,8]:
 for m,z in [('1.50','-2.25'),('1.99','-3.9601')]:
  m0=A(m)
  target=B(16,j,z)
  for L in [8,16,64]:
   b0=B(L,j,'0')
   # At threshold the x² in the integration weight cancels
   def value(x,an):
    y=1-x
    a=y**4+x*x
    c=y**4+x*x/(L*L)
    return 2*(1+x)*y**(j-1)/a.sqrt(analytic=an)/c.pow(C(j)/4,analytic=an)
   edge=C.integral(value,0,1,abs_tol=1e-25,rel_tol=1e-25).real/(16*A.pi()**2)
   cost=B(L,j,z)
   assert cost*99>100*b0 and cost<edge
   status='fitted' if L==16 else 'above-edge' if target>edge else 'unstable' if target<b0 else 'pole'
   for p in [1,2,3]:
    r=((4+p*p+A(0)).sqrt()-(m0*m0+p*p).sqrt())/(2-m0)
    kl=(1-m0**2/4).sqrt()*32*A.pi()
    assert kl>10
    print(L,j,p,m,*(out(x) for x in [cost,b0,edge,target]),int((r*10**7).lower().floor().unique_fmpz()),int((r*10**7).upper().ceil().unique_fmpz()),out(kl),status,sep=',')
