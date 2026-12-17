from fractions import Fraction as F
from math import comb
from flint import arb as A,ctx
from itertools import product
ctx.prec=150
rho=F(999999,1000000)
# Multiplicative cost for three shared coarse links
B=2+F(1152,1)/(1-F(32,49))
z=rho**-12-1
assert B<3400 and 20*z*3400<1
assert A(7).exp()>600 and A(151)/20>7
assert sum(F(1,8)*F(7,8)**j for j in range(10))==1-F(7,8)**10
print("future",B,"cost ppm",z.numerator*10**6//z.denominator)
for j in range(12):
 b=2**j
 assert F(b,8)*F(7,8)**j==F(7,4)**j/8
 # Every alignment, at the shortest allowed gap
 assert all((i//b+1)*b>=i and (i//b+2)*b<=i+2*b for i in range(b))
for n in range(1,161):
 p=F(comb(2*n,n),4**n)
 assert 4*n*p*p>=1
# Verify by explicit pair counting that the near-column envelope contains all common links
def links(u,a,step):
 x,y,z=u
 trail=[(x,y,z),(x+1,y,z)]
 if step:
  if a[0]:trail.append((x+1,y+1,z))
  if a[1]:trail.append((x+1,y+a[0],z+1))
 return set(zip(trail,trail[1:]))
def bits(k):return product([0,1],repeat=k)
for i,j in product(range(3),repeat=2):
 for u,v in product(range(-2,3),repeat=2):
  for p,q in product(bits(2),repeat=2):
   A1=links((i,2,2),p,True);A2=links((j,2+u,2+v),q,True)
   if A1&A2:assert i==j and max(abs(u),abs(v))<=1
# exhaustive finite diffusive norm and common-link bound
for l in range(1,5):
 def route(t):
  y=z=0;S=set();sites=[]
  for i in range(l):
   sites.append((y,z))
   a=t[2*i:2*i+2] if i<l-1 else (0,0)
   S|=links((i,y,z),a,i<l-1)
   y+=a[0];z+=a[1]
  return S,sites
 paths=[route(t) for t in bits(2*(l-1))]
 hist=[0]*(3*l+1)
 for (S,P),(T,Q) in product(paths,repeat=2):
  m=len(S&T);hist[m]+=1
  assert m<=3*sum(max(abs(x-u),abs(y-v))<=1 for (x,y),(u,v) in zip(P,Q))
 Z=sum(v*rho**(-4*k) for k,v in enumerate(hist))/len(paths)**2
 assert Z>=1+(rho**-4-1)*sum(F(comb(2*i,i),4**i)**2 for i in range(l))
 print('rows',l,len(paths),hist)
# moment identity for 3-node compression in LAW-0197
def f(n):
 return F(4,9)*F(1,2)**n+F(5,9)*sum(F(comb(n,2*j),2**n)*F(3,5)**j for j in range(n//2+1))
for n in range(6):assert f(n)==F(1,n+1)
assert f(6)!=F(1,7)
assert F(2*128,1)*F(9,10)**256<F(1,10**8)
assert F(1,4)*F(17,19)**2*F(9,10)>F(17,100)
K=A(1)/100
for M in [16,32]:
 mu=A(M-1)/M
 spatial=mu.sqrt().sqrt()
 fine=A(999999)/10**6
 cos=spatial/fine
 rt=spatial*(K/4).exp()
 assert 0<cos<1 and 0<rt<1
 assert abs((fine*cos)**4-mu)< A('1e-35') and abs((fine*cos*rt)**2*(-K/2).exp()-mu)<A('1e-35')
 A2=rt**4*(-2*K).exp()
 mass=A(2).log()-A2.log()/2
 assert A2>A('0.90') and mass<1
 def low(x):return int((x*10**8).floor().unique_fmpz())
 print("M A2 floor mass work1 work2",M,low(A2),low(A2*(A(17)/19)**2/4),low(mass),*(low(-4*rt.log()+2*K*(1-A(1)/(2*i+1))) for i in (1,2)))
# LAW-0197 contour restricted to one slice and selected cut subset
for beta in [9,17]:
 c=F(5,27)
 h=1/(6*beta+256*4*c)
 v=h*h/(2*(1-h*h/12))
 delta=h-6*beta*v-256*4*c*v/(1-9*v)
 assert 9*v<1 and delta>F(17,10000)
t=A(80)/10**6
assert 3400*((3*t).exp()-1)<A(5)/6 and 6*t.exp()<7
assert z<F(13,10**6)
# For 1% success and K=1e12, test both necessary budgets.
R=10**6
assert (A(67)*R/10**6).exp()>7*(10**12+1)
assert (A(34)*(R-1)/10000).exp()>200*(10**12+1)
print("same paths, disk RMS and general 1% query bounds exceed 10^12 at depth",R)
