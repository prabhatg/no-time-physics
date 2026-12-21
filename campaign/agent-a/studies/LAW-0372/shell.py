"""Quadratic threshold diagnostics in a specified exchanged-momentum prescription."""
import sympy as s
from itertools import product
from fractions import Fraction as F
import numpy as np
h,t,x,y,z=s.symbols('h t x y z',real=True)
def avg(expr):
    ans=0
    for (i,j,k,l),a in s.Poly(s.expand(expr),t,x,y,z).terms():
        if any(n%2 for n in (i,j,k,l)):continue
        assert i+j+k+l<=4
        ans+=a*{(0,0,0,0):1,(0,0,0,2):s.Rational(1,4),(0,0,0,4):s.Rational(1,8),(0,0,2,2):s.Rational(1,24)}[tuple(sorted((i,j,k,l)))]
    return s.simplify(ans)
p=s.Matrix([1,0,0,1]);q=s.Matrix([s.I*t,x,y,z]);k=h*p-q
def dot(a,b):return 2*a[0]*b[0]-a.dot(b)
e=s.eye(4)
def photon():
    R=0;J=0
    for j in range(4):
        a=e[:,j]
        E=k[0]*a[1:,:]-a[0]*k[1:,:]
        B=k[1:,:].cross(a[1:,:])
        U=h*e[1:,1];W=h*e[1:,2]
        sign=-1 if not j else 1
        R+=sign*4*(U.dot(E)+W.dot(B))**2
        S=U.cross(B)+E.cross(W)
        J+=sign*4*S.dot(S)
    return R,J-R
def dirac(b):
    def N(V):return 4*dot(h*p,V)*dot(k,V)-2*dot(h*p,k)*dot(V,V)
    v=h*p+k
    R=N(v[0]*e[:,0]+b*v)
    J=sum(N((v[j]*e[:,0]-v[0]*e[:,j])/2) for j in range(1,4))
    return R,J-R
def project(f):
    # 1/(-k^2) with q^2=-1. angular moments are inserted after expansion.
    f=s.Poly(s.expand(f),h)
    assert f.nth(0)==0
    d=dot(p,q)
    return avg(f.nth(2)-2*d*f.nth(1))
if __name__=='__main__':
    print('channel raw_scalar vertex_vector(J-R) where defined, seagull, total scalar')
    values={}
    for label,(R,V),seagull in [('scalar',((4*h*k[0])**2,0),8),('photon',photon(),0),('Dirac',dirac(0),4),('Dirac_full',dirac(s.Rational(1,2)),8)]:
        r,v=map(project,(R,V))
        values[label]=(r,v)
        print(label,r,v if label in ('Dirac','photon') else 'na',seagull,r+seagull)
    # Check via finite stencil on the unexpanded propagator using a spherical four-design.
    # Axes carry total weight 1/3 and sixteen sign vectors total 2/3.
    modes=list(np.eye(4))+list(-np.eye(4))+[np.array(u)*.5 for u in product([-1,1],repeat=4)]
    for name,(R,V) in [('scalar',((4*h*k[0])**2,0)),('Dirac',dirac(0)),('Dirac_full',dirac(s.Rational(1,2))),('photon',photon())]:
        for j,num in enumerate((R,V)):
            calc=s.lambdify((h,t,x,y,z),num/(1+2*h*dot(p,q)),'numpy')
            def grad(d):return sum((calc(d,*u)+calc(-d,*u)) for u in modes)/(48*d*d)
            est=(4*grad(1e-3)-grad(2e-3))/3
            assert abs(est-complex(values[name][j]))<1e-8
    print('angular identities and finite-stencil checks passed')
