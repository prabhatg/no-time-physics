"""Arb checks on the one-loop comparison and fixed references, not the beta-function derivation."""
from flint import arb as A,ctx
ctx.prec=170
p=A.pi()
def out(t,*x):print(t,*[v.str(10,radius=False) for v in x])
T=A('172.1')
U=A('1.22089e19')
k1=3/(5*(A('.35830')-A('.00011')*A('1.24'))**2)
k2=1/(A('.64779')-A('.00004')*A('1.24'))**2
k3=1/(A('1.1666')-A('.00314')*4/7+A('.00046')*A('1.24'))**2
def ratio(u):
 x=(u/T).log()/(8*p*p)
 a,b,c=k1-41*x/10,k2+19*x/6,k3+7*x
 C=a/6
 w=u*(-(b-8*C)*6*p*p).exp()
 g=u*(-(c-9*C)*4*p*p).exp()
 assert abs(g/w-(-4*p*p*(a/2-3*b/2+c)).exp())<A('1e-25')
 out('U W G G/W',u,w,g,g/w)
 return g,c
r=[ratio(u) for u in [U/2,U,2*U]]
g,K=r[1]
L=(U/g).log()
delta=-L/(4*p*p)
out('K shift alpha UV before after, fixed UV proton mass ratio and gravity ratio',delta,1/(4*p*K),1/(4*p*(K+delta)),(-2*L/9).exp(),(-4*L/9).exp())
C=A('.44')
floor=3/(16*p*p*C*56)
assert floor>A('.00077')
out('positive cap floor, massless gravity ratio',floor,2*p*C*56)
s=p*A('137.036')/3
m=s*9/13
y=A('6.95')
f=lambda h:(A('.06')+h/2)/y
out('two clock slopes, ratio coefficients, illustrative 1e-18 separation, residual sd',s,m,f(s),f(m),(s-m)/2,(9+(A('.3')*f(s))**2).sqrt())
out('one triplet illustrative y', (2*A('2.281701e9')*A('5e-11')).sqrt()/A('246.22'))
for n in [100,104]:
 for r in [40,42]:
  def read(m,skip):
   ids=list(range(0,m+1,skip))
   if ids[-1]!=m:ids.append(m)
   return len(ids)-1,sum(j-i for i,j in zip(ids,ids[1:]))
  t,tt=read(n,2)
  d,dd=read(2*r,2)
  print('T R, decimated raw, multiplicity',n,r,t,d/2,tt,dd/2)
  assert (tt,dd/2)==(n,r)
# independent thinning including 2 fixed endpoint events, estimate interior steps
for k in [100,80]:
 for q in [A('.25'),A('.5'),A('.75')]:
  out('steps q relative sd',A(k),q,((k-1)*(1-q)/q).sqrt()/k)
for q in [A('.25'),A('.5'),A('.75')]:
 out('q, ratio of densities to recover a typical 4D proper count length',q,q.sqrt().sqrt())
