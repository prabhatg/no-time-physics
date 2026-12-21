"""Boundary conditions, finite witnesses and gravitational translation."""
from z3 import Real, Solver, sat, unsat
from flint import arb,ctx,fmpq
from sympy import symbols, integrate, exp, oo, Rational, simplify
ctx.prec=140
# First vs second differences in an interval with zero extension.
st=Solver()
u,v,s=map(Real,['u','v','s'])
# Quadratic-weight second derivative constant. Opposite translates may cancel.
st.add(u+v==0,u!=0,u==1,s==2)
assert st.check()==sat
print('nontrivial cancellation',st.model()[v])
st.add(s*(u+v)!=0)
assert st.check()==unsat
# density smoothing has multiplier .75+.25 cos(2q)=1-.5 sin^2 q.
c=Real('cosine')
S=Solver()
S.add(c>-1,c<1, 2+2*c*c==4)
assert S.check()==unsat
print('exact smoothing tie on a nonconstant, nonstaggered Fourier mode unsat')
# Four real Higgs fields, 45 Weyl, 12 vectors. No prior on xi.
x=Real('xi')
S=Solver(); S.add(6*x==1,1-24*x>=0)
assert S.check()==unsat
print('nonnegative W with four conformal Higgs components unsat')
# Nonzero coupling difference preserving flat modular candidate with a bulk counterterm.
y,z=Real('xi_g'),Real('extra')
S=Solver(); S.add(y!=x,6*x==1,y+z==x,y==0)
assert S.check()==sat
print('same flat dictionary',S.model()[y],S.model()[z])
A=arb
pi=A.pi()
for label,a in [('minimal %',100/(24*pi)),('conformal %',-300/(24*pi)),('delta pp',-400/(24*pi)),
                ('contact M per scalar',-1/(4*pi*A(6).sqrt())),('contact S per scalar',-1/(2*A(6).sqrt()))]:
    assert a.rad()<A('1e-32')
    print(label,'%.10f'%float(a))
# Sum inverse radial spring constants at the last site = H_{2n}.
for n in [8,16,32,64]:
    R=fmpq(2*n+1,2)
    m=sum(2*R/(R**2-fmpq(2*j+1,2)**2) for j in range(n))
    assert m==sum(fmpq(1,k) for k in range(1,2*n+1)) and m>3
    print('n harmonic, edge stability halfwidth',n,'%.8f %.8f'%(float(A(m)),float(1/(2*A(m)))))
# coherent-state wedge challenge from LAW-0173
r,L=symbols('r L',positive=True)
f=exp(-r**2/(2*L**2))
assert simplify(integrate(r*f.diff(r)**2/2,(r,0,oo)))==Rational(1,4)
assert simplify(integrate(r*(f**2).diff(r,2),(r,0,oo)))==1
print('wedge bulk 1/4 - xi, completed 1/4')
