"""Outward arithmetic on analytic bounds. No interval ODE solver."""
from flint import arb as A,ctx
from itertools import combinations_with_replacement
from running import rep
ctx.prec=170
def out(s,*xs):
 print(s,*['%.10g'%float(x) for x in xs])
P=A.pi()
L=1/(16*P**2)
T=(A('1.22089e19')/A('172.1')).log()
k1=3/(5*(A('.35830')-A('.00011')*A('1.24'))**2)
k2=1/(A('.64779')-A('.00004')*A('1.24'))**2
k3=1/(A('1.1666')-A('.00314')*4/7+A('.00046')*A('1.24'))**2
K=[k1-2*L*T*41/10,k2+2*L*T*19/6,k3+14*L*T]
R=K[0]/2-3*K[1]/2+K[2]
out('low and one-loop SM UV',k1,k2,k3,*K,R)
a=A(1)
b=A('.5')
c=A('1.5')
# include positive terms only for gauge upper beta
h1=k1-2*L*T*(A('4.1')+L*(199*a/50+27*b/10+44*c/5))
d=19*A(1)/6-4*A(1)/3-L*(9*a/10+(35*A(1)/6+64*A(1)/3)*b+12*c)
e=7-2-L*(11*a/10+9*b/2+22*c)
out('barriers',h1,d,e)
assert h1>1 and d>0 and e>0 and k2*99/100>2 and k3*99/100>1/c
for tol in [0,1]:
 x=k2*(100-tol)/100
 y=k3*(100-tol)/100
 B=(1+2*L*d*T/x).log()/(2*L*d)
 D=(1+2*L*e*T/y).log()/(2*L*e)
 E=4*P*T
 offset=(3*k2/2+k3)*tol/100
 corr=2*L**2*(349*B/10+198*D/5+3*E/5)
 limit=R+offset+corr
 out('tol=%d integrals, offset, correction, ceiling, required ratio'%tol,B,D,E,offset,corr,limit,(-limit/(4*L)).exp())
 assert offset<A('.044') and limit<0 and R<A('-.40188') and E<488 and 2*L**2<A('.00008021')
 if tol==0: assert B<A('14.04') and D<A('23.70') and (-limit/(4*L)).exp()>33000
# all multisets, upper/lower admissible value of common coefficient v
def mx(x,y):return x if x>y else y
def mn(x,y):return x if x<y else y
counts=[0]*4
summ=[0,0]
for n in range(1,5):
 for ks in combinations_with_replacement('WGQUDLE',n):
  counts[n-1]+=1
  a,b,c=[sum(round(rep[k][0][j]*10) for k in ks) for j in range(3)]
  # required differences are strictly positive in full 1% box
  if b<=a or c<=a:continue
  lo,hi=A(0),A(100)
  for q,k,m in [(K[1],k2,b-a),(K[2],k3,c-a)]:
   l=(q-K[0]-k/100)*10/m
   h=(q-K[0]+k/100)*10/m
   assert l>0
   lo,hi=mx(lo,l),mn(hi,h)
  if hi<lo:continue
  assert hi>lo
  summ[0]+=1
  C=K[0]/(6+A(a)/10)
  cap=C+4*L*(A('1.22089e16')).log()/3
  assert hi<C or lo>cap or (hi>C and lo<cap)
  phys=hi>C and lo<cap
  summ[1]+=int(phys)
  out(''.join(ks)+' flat='+str(phys),lo,hi,C,cap)
print('counts, ray and flat passes',counts,summ)
