import sympy as sp
from math import gcd, prod
from flint import arb as A,ctx
import z3
ctx.prec=180
def show(label,*xs): print(label,*[x.str(13) if isinstance(x,A) else x for x in xs])
def certify(label,*c):
    u=z3.Solver()
    u.add(*c)
    r=u.check()
    assert r==z3.unsat
    print(label,r)
# Hyperbolic basis and covolume of 2D shear lattice
J=sp.diag(1,-1,-1,-1)
B=sp.Matrix([[1,1,1,0],[1,0,1,0],[0,1,1,0],[0,0,0,1]])
H=sp.Matrix([[0,1,0,0],[1,0,0,0],[0,0,-1,0],[0,0,0,-1]])
assert B.T*J*B==H and abs(B.det())==1
a,b=sp.symbols('a b')
T=sp.Matrix([[1,a*a+b*b,a+b,a-b],[0,1,0,0],[0,a+b,1,0],[0,a-b,0,1]])
assert sp.simplify(T.T*H*T-H)==sp.zeros(4)
assert abs(sp.Matrix([[1,1],[1,-1]]).det())==2
print('hyperbolic split and parity shear passed')
x,y=z3.BitVecs('x y',8)
certify('parity of square complement',(x*x+y*y)%2==0,(x-y)%2!=0)
certify('parity converse',x%2==y%2,(x*x+y*y)%2!=0)
def nprime(p,e):
    if p==2:return 2**e
    if p%4==3:return p**(2*(e//2))
    return p**e + e*(p-1)*p**(e-1)
table={}
# Count raw and primitive residues directly and an alternative torus modulo 2d.
for d in range(1,129):
    pairs=[(r,s) for r in range(d) for s in range(d) if (r*r+s*s)%d==0]
    raw=len(pairs)
    prim=sum(gcd(d,r+s,r-s,(r*r+s*s)//d)==1 for r,s in pairs)
    direct=[(x,y) for x in range(2*d) for y in range(2*d) if (x*x+y*y)%(2*d)==0]
    assert len(direct)==2*raw
    assert sum(gcd(d,x,y,(x*x+y*y)//(2*d))==1 for x,y in direct)==2*prim
    assert raw==prod(nprime(int(p),int(e)) for p,e in sp.factorint(d).items())
    assert raw==prim+sum(table[m][1] for m in sp.divisors(d) if m!=d)
    table[d]=raw,prim
print('all d through 128 checked. d, raw, primitive')
for d in [1,2,3,4,5,6,7,8,9,12,25,64,81,125,128]: print(d,*table[d])
# Euler series with variable t=1/p
t=sp.symbols('t')
for chi,series in [(1,1/(1-t**2)+(1-t)*t**2/(1-t**2)**2),
                   (-1,(1+t**3)/(1-t**4)),(0,1/(1-t**2))]:
    assert sp.cancel(series-(1-chi*t**3)/((1-t**2)*(1-chi*t**2)))==0
print('Euler products passed')
catalan=A.const_catalan()
pi=A.pi()
c0=3/(2*pi*catalan)
z2=A(2).zeta()
z3a=A(3).zeta()
z4=A(4).zeta()
euler=z2*catalan/(pi**3/32)
Z=A(19)/4
raw=pi**2*c0/2 * Z**1.5 * euler*z3a
C=pi**2*c0/2 * Z**1.5 * (euler/z3a) * (z3a/z4)**2
assert (raw-4*z3a*Z**1.5).contains(0)
assert (C-raw/z4**2).contains(0)
assert 49<raw<50 and 42<C<43
show('C0 Euler raw primitive',c0,euler,raw,C)
k=A('.99')
show('raw and primitive n limit',8*raw.sqrt()/k,8*C.sqrt()/k)
def ctail(j):
    s=A(1)/2**(j+1)
    return C*(4/(5*A(5)**.25)+Z.sqrt()*s/2)
bin_cost=k/8
inv_cost=k*A(2).log()/4
for j in range(8):
    show('prefix removed, cap, bin n limit, full n limit',j,ctail(j),
        j+ctail(j).sqrt()/bin_cost,j+ctail(j).sqrt()/inv_cost)
assert 43<4+ctail(4).sqrt()/bin_cost<44
assert 32<3+ctail(3).sqrt()/inv_cost<33
n,V=z3.Reals('n V')
certify('bin cost',n>=44,V<=1,(99*(n-4))**2<=800**2*V*z3.RealVal('24.181'))
assert ctail(4)<A('24.181')
certify('full cost',n>=33,V<=1,(99*693*(n-3))**2<=400000**2*V*z3.RealVal('25.64'))
assert ctail(3)<A('25.64') and A(2).log()>A('.693')
for m in [43,57,84,202]:
    n=2*m
    show('m, bin power, full power, gain, attempts',m,
         (bin_cost*(n-4))**2/ctail(4),
         (inv_cost*(n-3))**2/ctail(3),
         bin_cost*2**n/ctail(n-1),A('.95')*4**n/ctail(n-1))
# Invert the bound for the minimum necessary density at unit absolute power.
lam=16*catalan/(pi**3*z4)
B=4*z3a/z4**2
M=4/(5*A(5)**.25)
show('B M lambda old intensity',B,M,lam,lam*Z)
def lower(n,alpha,j):
    def h(r):return B*r**3*(M+r/2**(j+2))-(alpha*(n-j))**2
    l=A(0)
    u=A(64)
    assert h(l)<0<h(u)
    for _ in range(80):
        b=(l+u)/2
        if h(b)<0:l=b
        elif h(b)>0:u=b
        else: raise ValueError('unresolved bisection')
    return lam*l.union(u)**2
for m in [43,57,84,202]:
    for name,alpha in [('bin',bin_cost),('full',inv_cost)]:
        t=[lower(2*m,alpha,j) for j in range(16)]
        j=max(range(len(t)),key=lambda i:float(t[i]))
        assert all(t[j]>t[i] for i in range(len(t)) if i!=j)
        show('m test j density multiplier',m,name,j,t[j],t[j]/(lam*Z))
