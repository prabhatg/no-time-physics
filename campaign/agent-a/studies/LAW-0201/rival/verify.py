"""Independent moment and dual certificate checker using only stored data."""
from fractions import Fraction as R
from pathlib import Path
import csv,sympy as S
from math import prod
def read(path):
 with open(path+'.csv') as f:
  it=csv.reader(f)
  next(it)
  return [tuple(map(R,r)) for r in it]
def places(x,k=10**8):
 return int(x*k//1)
records=read('spectra')
Z,A,B,C=zip(*records)
assert Z==(1,R(3,2),2,3,4,6,8,16)
assert all(a>=0 and b>=0 and c>0 and a+b==2*c for _,a,b,c in records)
probes=read('probes')
Q=[0,1,4,-R(9,4),-R(199**2,100**2),R(1,16),R(1,4)]
def F(w,q):return sum(v/(z+R(q,4)) for z,v in zip(Z,w))
assert [r[0] for r in probes]==Q+[9,16,64,256]
for q,a,b in probes:
 assert F(A,q)==a and F(B,q)==b
 assert (a==b)==(q in Q)
 if q>4:
  print('additional ratio',q,places(b/a),'above 1%',100*b>101*a,'1% intervals overlap',99*b<101*a)
assert probes[-1][2]/probes[-1][1]==max(b/a for q,a,b in probes)
assert 99*sum(B)>101*sum(A) and sum(B)-sum(A)==1
print('seven M lower, upper, ratio',*(places(t) for t in [sum(A),sum(B),sum(B)/sum(A)]))
x=S.Symbol('x')
def denom(qs):return prod(x+S.Rational(q)/4 for q in qs)
def endpoint(ms):return prod((x-z)**(1 if z in (1,16) else 2) for z,a in zip(Z,ms) if a)
def dual(qs,H):
 # verify H/D equals a linear combination of readings exactly
 D=denom(qs)
 assert S.degree(H,x)<len(qs)
 total=S.Integer(0)
 for q in qs:
  W=S.cancel(D/(x+S.Rational(q)/4))
  y=-S.Rational(q)/4
  total+=H.subs(x,y)/W.subs(x,y)*W
 assert S.expand(total-H)==0
for ms in (A,B):
 V=endpoint(ms)
 assert V==(x-1)*(x-2)**2*(x-4)**2*(x-8)**2 if ms==A else V==(x-S.Rational(3,2))**2*(x-3)**2*(x-6)**2*(x-16)
 D=denom(Q)
 dual(Q,D-V)
 for q in [9,16,64,256]:
  y=-S.Rational(q,4)
  r=D.subs(x,y)/V.subs(x,y)
  assert r>0
  H=S.cancel((D-r*V)/(x-y))
  dual(Q,H)
# weights yielding the sharp next-reading bounds by Gaussian or Lobatto quadrature
eight=Q+[256]
D=denom(eight)
def integral(P):
 return sum(w*P.subs(x,z)/D.subs(x,z) for z,w in zip(Z,C))
vals=[]
for n,h in [(4,S.Integer(1)),(3,(x-1)*(16-x))]:
 H=S.Matrix([[integral(h*x**(i+j)) for i in range(n)] for j in range(n)])
 b=S.Matrix([integral(h*x**(i+n)) for i in range(n)])
 P=x**n-sum(c*x**i for i,c in enumerate(H.inv()*b))
 assert all(integral(P*h*x**i)==0 for i in range(n))
 assert S.Poly(P,x).count_roots(1,16)==n
 assert P.subs(x,1)*P.subs(x,16)!=0
 T=D-(1 if n==4 else -1)*h*P**2
 dual(eight,T)
 vals.append(R(integral(T)))
 print('orthogonal polynomial ascending',*[P.coeff(x,i) for i in range(n+1)])
lo,hi=vals
assert sum(A)<lo<sum(C)<hi<sum(B)
print('eight M lower, upper, ratio',places(lo),places(hi),places(hi/lo))
for V in (A,B):assert 100*abs(F(V,256)-F(C,256)) < F(C,256)
data=read('tail')
assert len(data)==36
for t in (32,256,65536,2**40):
 items=[(u,m) for T,q,u,m in data if T==t and q==256]
 assert list(z for z,m in items)==list(Z)+[t]
 assert all(m>0 for z,m in items)
 assert all(2*m>w for (_,m),w in zip(items,C))
 assert items[-1][1]==R(t,512)
 for q in eight:assert sum(m/(z+R(q,4)) for z,m in items)==F(C,q)
 print('tail',t,'total ratio',places(sum(m for z,m in items)/sum(C)))
