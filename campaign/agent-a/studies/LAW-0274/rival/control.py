"""Finite witnesses. No fitting to physics data."""
import numpy as np
import sympy as sp
from flint import arb as A, ctx
from z3 import Solver, Ints, Real, Abs, sat, unsat
ctx.prec=180
def query(label,expected,*conditions):
    s=Solver()
    s.add(*conditions)
    check=s.check()
    print(label,check)
    assert check==expected
def rep(label,*xs):
    print(label,*(x.str(11) for x in xs))

x=sp.Symbol("x")
for P in [(x-4)**2,(x-1)*(x-2)*(x-4)**2]:
    coeffs=list(map(int,sp.Poly(sp.expand(P),x).all_coeffs()[::-1]))
    count=sum(abs(k) for k in coeffs)
    v=Ints(' '.join('v'+str(i) for i in range(len(coeffs))))
    rules=[sum((i**k)*y*4**i for i,y in enumerate(v))==0 for k in (0,1)]
    if len(v)>3:
        rules+=[sum(y*t**i for i,y in enumerate(v))==0 for t in (1,2)]
    rules.append(v[-1]>0)
    cost=sum(Abs(y) for y in v)
    query('dyadic_floor_'+str(count),unsat,*rules,cost<count)
    query('dyadic_at_floor_'+str(count),sat,*rules,cost==count)
    query('dyadic_unique_'+str(count),unsat,*rules,cost==count,sum(Abs(y-k) for y,k in zip(v,coeffs))>0)
    print('coefficients degree, mass², mass⁴, log-moment',coeffs,
          *[int(P.subs(x,i)) for i in (1,2,4)],int(sp.diff(P,x).subs(x,4)))
    r=2*A(2).sqrt()
    cubic=sum(a*r**j for j,a in enumerate(coeffs))
    rep('cubic polynomial, z=.5 weighted difference',cubic,cubic*(A('.5').sqrt()**3-A('.75').sqrt()**3))
    assert cubic>0
    for z in [A('.01'),A('.5'),A('1'),A('2')]:
        def kernel(profile,j):
            m2=profile*2**j
            return m2*m2*(m2.log()-A('1.5'))
        delta=sum(a*(kernel(z,j)-kernel((1+z)/2,j)) for j,a in enumerate(coeffs))
        assert abs(delta)<A('1e-45')

D=sp.diag(8,9,10)
def block(a,b):
    return sp.Matrix([[4,a,b],[a,4,a],[b,a,4]])
q=sp.sqrt(sp.Rational(2,5))
B0=block(1,4*q)
B1=block(2,q)
def characteristic(B):
    return (D+(x-1)*B).charpoly().as_expr().expand()
def checkblock(B):
    for H in [B,D-B]:
        minors=[sp.simplify(H[:i,:i].det()) for i in (1,2,3)]
        assert all(y>0 for y in minors)
        print('principal minors',*minors)
for A0,A1 in [(B0,B1),(block(0,sp.sqrt(2)),block(1,0))]:
    assert characteristic(A0)==characteristic(A1)
    for b in (A0,A1):checkblock(b)
assert characteristic(block(1,4*q+sp.Rational(1,100)))!=characteristic(B1)
print('full characteristic equality and off-family mismatch passed')

z=Real('z')
p=Real('p')
query('cold_diagonal_rephasing',unsat,z>0,p==4*z,5*z*z==2,p*p==z*z)
query('mistuned_far_edge',unsat,z>0,5*z*z==2,2+(4*z+1/100)**2==8+z*z)
r=Real('r')
query('no_commuting_single_ray_offset',unsat,r>0,z>0,r*r/(1+z)==r*r/(1+2*z))
# Imaginary jump above the first threshold for one compressed mixing.
b=Real('b')
query('no_mixing_in_first_cubic',unsat,z>0,b!=0,2*z*b*b==0)

def root(H):
    e,V=np.linalg.eigh(H)
    assert min(e)>0
    return (V*np.sqrt(e))@V.T
B0,B1,D=[np.array(m,dtype=float) for m in (B0,B1,D)]
U=root(D-B0)
C=U@root(np.linalg.inv(U)@B0@np.linalg.inv(U))@U
Y=np.linalg.solve(U,C)
assert np.linalg.norm(U@Y-Y.T@U)<1.e-12
for angle in [.0,1.,2.315]:
    for z in np.linspace(0,3,41):
        phi=np.sqrt(z)*np.exp(1j*angle)
        M=np.block([[U,-phi.conjugate()*Y],[phi*Y,U]])
        K=np.kron(np.eye(2),D+(z-1)*B0)
        assert np.linalg.norm(M.conj().T@M-K)<1.e-11
        assert max(abs(np.linalg.eigvalsh(K)-np.linalg.eigvalsh(np.kron(np.eye(2),D+(z-1)*B1))))<1.e-11
print('123 backgrounds including zero. Matrix and spectrum absolute errors < 1e-11')
def cut(s,K):
    w=np.diag(D)
    u=w[:,None];v=w[None,:]
    beta=np.sqrt(np.maximum(0,(s-u-v)**2-4*u*v))/s
    beta[s<(np.sqrt(u)+np.sqrt(v))**2]=0
    return np.sum(K**2*beta)
assert cut(33,B0)==cut(33,B1)
assert abs((cut(35,B1)-cut(35,B0))-36/35)<1.e-10
for s in [33,35,37,42,200]:
    print('s baseline changed',s,*['%.10g'%cut(s,k) for k in [B0,B1]])
a=A(3)/35
s0=16*a.sqrt()+4*a
s1=16*a.sqrt()+16*a
rep('Arb scalar totals 35 ratio',s0,s1,s1/s0)
assert (s1-s0-A(36)/35).contains(0)
