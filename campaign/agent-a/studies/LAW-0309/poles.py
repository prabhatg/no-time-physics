"""Arb real-axis coefficients. Numerical contours are diagnostics only."""
from flint import arb as A,ctx
import sympy as sy
import numpy as np
from scipy.special import exp1
ctx.prec=180
def H(z,d):
    l=z.exp()*(-(-z).ei())
    return 1-z*l if d==2 else 1+z-z*(2+z)*l
for h in [1,2,4,8,16,32,64,128,256,1024]:
    z=A(1)/(4*h*h)
    for d in [2,4]:
        a=H(z,d)
        neg=1-(-z).exp() if d==2 else 1+(z-1)*(-z).exp()
        assert 0<neg<=d*z/2
        assert 0<1-a<d*z*(1+(1/z).log())/2
        print('IR Lsqrtlambda dim H deficit negative',h,d,*[q.str(12) for q in [a,1-a,neg]])
x,t,z=sy.symbols('x t z',real=True)
# Exact rational identities beneath spectral transforms. Integrals use n!.
def avg(f):
    return sum(c*sy.factorial(i) for (i,),c in sy.Poly(f,x).terms())
assert avg(x*(2-x))==0 and avg((2-x))==1
assert sy.cancel((z+2)*x*(2-x)/(x+z)-x*(2-x)**2/(x+z)-x*(2-x))==0
for j in range(17):
    # Bessel J0 series under the mass integral.
    assert avg(x**j*(2-x))==(1-j)*sy.factorial(j)
print('Stieltjes identity, mass moments exact')
# Naive, Wilson rW=1 in Euclidean space with temporal z_t=exp(i a p0).
l,b=sy.symbols('l b',nonzero=True)
c=(l+1/l)/2;s2=1-c*c;k=(b+1/b)/2
fn=sy.factor(s2+1-k*k);fw=sy.factor(s2+1-k*k+(2-c-k)**2)
assert sy.cancel(fw-(6-4*k-(4-2*k)*c))==0
print('naive determinant',fn)
print('Wilson determinant',fw)
for dim in [2,4]:
    from itertools import product
    corners=list(product([1,-1],repeat=dim))
    print('lattice spacetime dimensions, naive, Wilson',dim,len(corners),sum(sum(1-i for i in r)==0 for r in corners))
# Complex z plane. Circles around zero are illegal across the cut.
for rho in [1,16,256]:
    for dim in [2,4]:
        lam=rho/2 if dim==2 else np.sqrt(np.pi*rho/24)
        for center,radius in [(2,1.9),(-2+1.6j,1.59),(-2-1.6j,1.59),(1+2j,1.9)]:
            for n in [512,2048]:
                p2=center+radius*np.exp(2j*np.pi*np.arange(n+1)/n)
                z=p2/(4*lam)
                l=np.exp(z)*exp1(z)
                Hs=1-z*l if dim==2 else 1+z-z*(2+z)*l
                phases=np.angle(Hs[1:]/Hs[:-1])
                wind=round(sum(phases)/(2*np.pi))
                assert wind==0 and max(abs(phases))<.2
                print('winding',rho,dim,center,radius,n,wind,'%.9g'%min(abs(Hs)))
# independent radial integral at the physical axial Laplace momenta
import mpmath as mp
mp.mp.dps=35
for dim in [2,4]:
    for a in ['.02','.1','1','10']:
        y=mp.mpf(a)
        # tau^2 exponent coefficient 1. rapidity integrations reduce to K0,K1.
        # 4d check via equivalent radial moment integral using gamma densities
        w=mp.quad(lambda x: mp.exp(-x)*x*(1 if dim==2 else 2-x)/(x+y),[0,1,mp.inf])
        assert abs(A(str(w))-H(A(a),dim))<A('1e-30')
        print('spectral quadrature',dim,a,H(A(a),dim).str(10))
# Anchor finite differences and Lorentz-frame contraction, exact
from sympy import Rational as F
Q=sy.diag(1,-1,-1,-1)
A0=sy.Matrix([1,0,0,0]);axes=[A0]
for j in (1,2,3):
    for sign in [-1,1]:
        e=F(5,4)*A0;e[j]=sign*F(3,4);axes.append(e)
c=[F(28,3)]+[-F(8,9)]*6
assert sum(c)==4 and sum((v*v.T*w for w,v in zip(c,axes)),sy.zeros(4))==Q
for j in (1,2,3):
    assert sum(v*i**j for i,v in enumerate([0,-F(5,2),2,-F(1,2)]))==int(j==2)
    assert sum(v*i**j for i,v in enumerate([0,F(1,2),-F(1,2),F(1,6)]))==int(j==3)
print('twenty-one exterior anchor coefficients exact')
