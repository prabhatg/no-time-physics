from math import pi
from functools import lru_cache
import numpy as np
from scipy.special import roots_jacobi, roots_legendre
from scipy.optimize import brentq
import sympy as sp
import z3
V=2*pi/3
A=np.array([.2,.4,.6,.8])
def F(a):return (1-a)**4*(1+2*a)/8
def P(a):return -(1-a)**3*(1+5*a)/4
@lru_cache(None)
def nodes(n):
    return roots_jacobi(n,.5,1.5)
def gain(a,L,n=80):
    t,w=nodes(n)
    m=(1-a*a)/2
    u=1-m*(1-t)
    H=L(1.)
    return H-4/(pi*P(a))*m**3*(w@((L(u)-u*H)/u**2))
def wave(a,q,n=80):
    return gain(a,lambda u:u*np.sinc(q*u),n)
q0=brentq(lambda q:wave(.4,q),1,2,xtol=1e-14)
print('null', '%.12f'%q0)
assert abs(q0-1.930125)<5e-6
print('cycles, even gains across a, sine future at .4')
for q,ref in zip([0,.125,.5,1,2,4,q0],[1,.995868599,.9292053095,.6831137416,-.0322690406,-.0281704291,0]):
    r=[wave(a,q) for a in A]
    assert abs(r[1]-ref)<5e-6
    assert max(abs(wave(a,q,160)-b) for a,b in zip(A,r))<1e-11
    sine=0 if q==0 else gain(.4,lambda u:2*np.sin(pi*q*u/2)**2/(q*pi))
    print('%.9f'%q,*('%.10f'%x for x in [*r,sine]))
assert abs(r[2])>.001
print('constant check',max(abs(wave(a,0)-1) for a in A))
def transform(n):
    return np.array([[gain(a,lambda u:u**(j+1)/(j+1),n) for j in range(4)] for a in A])
M=transform(64)
L=lambda u:u-u*u+u**3/6+3*u**4/16
coef=np.linalg.solve(M,[gain(a,L,128) for a in A])
print('gain matrix')
for row in M:print(*('%.10f'%x for x in row))
print('inverse',' '.join('%.9f'%x for x in coef),'condition','%.6f'%np.linalg.cond(M))
assert max(abs(coef-[1,-2,.5,.75]))<1e-7
# Intersections over the future half only, at zero wave.
def common(a,b,n):
    a,b=max(a,b),min(a,b)
    t,w=roots_legendre(n)
    u=a*a+(1-a*a)*(1+t[:,None])/2
    # for a=b restrict to one octant and double
    lim=pi/4 if a==b else pi/2
    phi=lim*(1+t)/2
    c,d=a*np.cos(phi),b*np.sin(phi)
    D=1/(1-u)
    def root(r,x):return (u-r*r)/(x+np.sqrt(x*x+D*(u-r*r)))
    ra,rb=root(a,c),root(b,d)
    end=np.minimum(ra,rb)
    p=end.copy()
    if a!=b:
        sel=d>c
        p[:,sel]=np.minimum(p[:,sel],(a*a-b*b)/(2*(d[sel]-c[sel])))
    def prim(x,l,r):return ((u-r*r)*x*x/2-2*l*x**3/3-D*x**4/4)/u
    I=prim(p,c,a)+prim(end,d,b)-prim(p,d,b)
    return (2/V)*(1-a*a)/2*lim/2*(2 if a==b else 1)*(w@I@w)
def cov(n):
    return np.array([[4*(F(max(a,b))-2*common(a,b,n))/(a*P(a)*b*P(b)) for a in A] for b in A])
C=cov(384)
C0=cov(192)
print('shared .4 overlap, ln ratio SD sqrtN','%.11f'%(2*common(.4,.4,384)),'%.9f'%np.sqrt(C[1,1]/2))
print('future contrast covariance x N')
for row in C:print(*('%.7f'%x for x in row))
print('refinement difference','%.3g'%np.max(abs(C-C0)))
assert abs(2*common(.4,.4,384)-.02249838199)<5e-10
assert np.linalg.eigvalsh(C)[0]>0
B=np.linalg.inv(M)
print('inferred coefficient SD sqrtN',*('%.4f'%x for x in np.sqrt(np.diag(B@C@B.T))))
for q in [0,1,q0]:
    R=np.array([wave(a,q) for a in A])
    sig=np.sqrt(.5/(R@np.linalg.solve(C,R)))
    print('known even wave', '%.9f'%q,'optimal SD sqrtN %.7f'%sig,'count for 3 SD at .01 %.5g'%((300*sig)**2))
# Angular algebra and shifted cap combination
u,a=sp.symbols('u a', positive=True)
d=a*(1-u)
assert sp.cancel((d+2*a*u)/u**2+d/(1-u)**2 - a/(u**2*(1-u)))==0
s,t,h,j,i,b,c=z3.Reals('s t h j i b c')
def check(name,*constraints):
    z=z3.SolverFor("QF_NRA")
    z.add(*constraints)
    print(name,z.check())
    assert z.check()==z3.unsat
x=s*t
def response(b,c):return i+h*(b*b-c*c)+2*j*b*c
check('scalar null',h==0,j==0,response(b,c)!=response(-c,b))
check('orthogonal sum',response(b,c)+response(-c,b)!=2*i)
check('two-axis injectivity',response(1,0)==response(0,1),2*b*b==1,response(b,b)==response(-b,b),z3.Or(h!=0,j!=0))
check('parity',s+t==0,s-t==0,z3.Or(s!=0,t!=0))
