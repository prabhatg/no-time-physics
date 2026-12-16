from itertools import product
from math import isqrt
from flint import arb as A, ctx
import sympy as sp
import z3
ctx.prec=180

# Ordered integer turn to the reference endpoint.
H=sp.diag(1,-1,-1,-1)
u=sp.Matrix([1,1,0,0])
v=sp.Matrix([1,0,1,0])
X=u+v
G=sp.Matrix.hstack(u,v,sp.Matrix([1,1,1,0]),sp.Matrix([0,0,0,1]))
assert abs(G.det())==1 and G.T*H*G==sp.Matrix([[0,1,0,0],[1,0,0,0],[0,0,-1,0],[0,0,0,-1]])
units=[]
for xyz in product(range(-1,2),repeat=3):
    l=sp.Matrix([1,*xyz]); r=X-l
    if (l.T*H*l)[0]==(r.T*H*r)[0]==0:units.append(l)
assert len(units)==2 and u in units and v in units
stabs=[]
for t in product(range(-1,2),repeat=4):
    B=sp.Matrix(2,2,t)
    if B.T*B==sp.eye(2):stabs.append(B)
assert len(stabs)==8
print('ordered decompositions, ordered stabilizer, unordered stabilizer',len(units),len(stabs),2*len(stabs))
C,V=z3.Reals("C V")
s=z3.Solver()
s.add(V>0,2==2*len(stabs)*V*C,C*8*V==2)
assert s.check()==z3.unsat
print('historical C2 agrees with scaled Jacobian',s.check())

# Input order is P1², P2², P3², P1.P2, P1.P3+1, P2.P3.
a,b,c,d=sp.symbols('a b c d',positive=True)
x,y,z,l,m,n=xs=sp.symbols('x y z l m n')
vals=[x,z-6*n+9*y,m-3*l,-a*l,-a*y/2,-a*(n-3*y/2)]
D=sp.Matrix(vals).jacobian(xs).det().factor()
assert D**2==a**6/4
J=sp.Matrix([2/(a*c),2/(b*d),6/(a*d)]).jacobian([c,d,b]).det().factor()
assert J==24/(a**2*b**2*c**2*d**3)
print('constraint and height determinants',D,J)
print('even-norm index check mod 2',sum(sum(i)%2==0 for i in product(range(2),repeat=4)), 'of 16')
# Conservative enclosure from LAW-0217 volume supplied as input.
V=A('.0763304661814','4e-14')
pi=A.pi()
C0=1/(8*pi*V)
C2=1/(8*V)
F=2*C0
Z=A(15)/4
D2=F*6*A(2).log()/Z
D3=F*16*A(2).log()/(3*Z)
assert (D3/D2-A(8)/9).contains(0)
for name,j in zip(['C2','F','hard D2(1)','hard D3(1,1,3)','pair weight','triple weight'],
                  [C2,F,D2,D3,1/((2*pi)**2*D2),1/((2*pi)**3*D3)]):
    print(name,j.str(12))
# Check a change from U plus a negative coordinate to (+,-,-).
S=sp.Matrix([[1,1,1],[1,0,1],[0,1,1]])
assert abs(S.det())==1 and S.T*sp.diag(1,-1,-1)*S==sp.Matrix([[0,1,0],[1,0,0],[0,0,-1]])
q,p,h=sp.symbols("q p h")
# geometric local sums with A=1*h and B=1*id at odd primes
series=(1/(1-q)-h/(1-h*q)-p/(1-p*q)+p*h/(1-p*h*q))/((1-p)*(1-h))
target=(1-p*h*q**2)/((1-q)*(1-p*q)*(1-h*q)*(1-p*h*q))
assert sp.cancel(series-target)==0
assert sp.cancel((1+2*q)/(1-q) - (1-4*q**2)/((1-q)*(1-2*q)))==0
print('odd-prime and 2-adic Euler factors checked')
# Finite shell census by divisors and primitive inversion.
N=65536
r=[0]*(N+1)
t=[0]*(N+1)
for f in range(1,N+1):
    if f%4==0:continue
    val=(0,1,0,-1)[f%4]
    for k in range(f,N+1,f):
        r[k]+=4*val
        t[k]+=8*f
for dcount,L in [(2,r),(4,t)]:
    vals=[0]*65
    for y0 in product(range(-8,9),repeat=dcount):
        u0=sum(j*j for j in y0)
        if 0<u0<=64:vals[u0]+=1
    assert vals==L[:65]
cnt=[r[i]*t[i] for i in range(N+1)]
for i in range(1,N//4+1):
    for k in range(2,isqrt(N//i)+1):
        cnt[i*k*k]-=cnt[i]
assert min(cnt)>=0
for R in (8,16,32,64,128,256):
    K=sum(cnt[:R*R+1])
    print('R primitive count scaled by pi^3 R^4',R,K,(A(K)/(pi**3*R**4)).str(10))
lam=16*A.const_catalan()/(pi**3*A(4).zeta())
assert lam>A('.436709404068') and lam<A('.436709404070')
print('asymptotic lambda',lam.str(14))
