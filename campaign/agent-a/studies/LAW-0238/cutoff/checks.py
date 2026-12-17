"""Exact Laurent polynomial integration of a Legendre transform through order 4."""
from sympy import Rational as R
from collections import defaultdict
import z3 as z
from math import sqrt
def add(*args):
    S=defaultdict(int)
    for a in args:
        for k,v in a.items(): S[k]+=v
    return {k:v for k,v in S.items() if v}
def mul(*args):
    S={(0,0):1}
    for a in args:
        if not isinstance(a,dict):a={(0,0):a}
        T=defaultdict(int)
        for (i,j),v in S.items():
            for (k,l),w in a.items():T[i+k,j+l]+=v*w
        S=T
    return {k:v for k,v in S.items() if v}
def grad(a,b):
    return add(*[mul({k:k[i]*v for k,v in a.items()},{k:-k[i]*v for k,v in b.items()}) for i in range(2)])
def lap(a):return {k:-sum(i*i for i in k)*v for k,v in a.items()}
def hess(a,i,j):return {k:-k[i]*k[j]*v for k,v in a.items()}
def P(a,b):
    return add(mul(hess(a,0,0),hess(b,1,1)),mul(-1,hess(a,0,1),hess(b,0,1)))
def mean(*args):return mul(*args).get((0,0),0)
def cosine(i,j):return {(i,j):R(1,2),(-i,-j):R(1,2)}
u=cosine(1,0)
v=cosine(0,1)
d=cosine(1,1)
assert not P(u,u)
for test,phi in enumerate((add(u,v),add(u,v,d),add(u,v,d,cosine(1,2),mul(2,cosine(3,1))))):
    p=P(phi,phi)
    G=grad(phi,phi)
    D=mean(phi,p)
    J=mean(G)
    Q=mean(grad(G,G))
    N=mean(p,{k:t/sum(i*i for i in k) for k,t in p.items() if any(k)})
    print('planar means J,D,Q,N',J,D,Q,N)
    if test==0:assert Q==1 and N==R(1,8)
    if test==1:assert D==R(3,4) and J==2
    assert not mean(G,p)
    assert mean(G,lap(phi))==-4*D/3
    def inv(a,b):
        # Terms of order one, two, three in Legendre dual at fixed hub point
        return mul(-a,phi),mul(b*a*a/2,G),mul(-b*b*a**3/4,grad(phi,G))
    a,b,c,f=map(R,[2,3,5,7])
    x,y,z0=inv(a,b)
    l,m,n=inv(c,f)
    assert mean(z0)==-b*b*a**3*D/3
    assert mean(grad(x,m))+mean(grad(y,l))==-2*a*c*(a*b+c*f)*D/3
    assert mean(grad(x,n))+mean(grad(y,m))+mean(grad(z0,l))==-a*c*(a*b-c*f)**2*Q/8
    assert mean(x,P(l,l))==-a*c*c*D
    assert mean(x,P(l,m))+mean(x,P(m,l))+mean(y,P(l,l))==0
print('Legendre checks through fourth order and collinear null verified')
def check(title,*conds,ok=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*conds)
    result=s.check()
    print(title,result)
    assert result==ok
x,y,p,q,C,t,g,L,v,a,b=z.Reals('x y p q C t g L v a b')
check('independent angular gradients give nonzero mixed minor', x*q!=y*p, (x*x+p*p)*(y*y+q*q)==(x*y+p*q)**2)
check('collinear control',x==1,p==1,y==2,q==2,(x*x+p*p)*(y*y+q*q)==(x*y+p*q)**2,ok=z.sat)
check('finite triangle amplitude obstructs uniform quadratic dominance',t>0,g>0,C>=0, 8*C<3*g*t, 3*g*t*t*t<=8*C*t*t)
check('zero spatial stiffness loses derivative dominance',a>0,L>0,q>0,C==0, a*q**4<=C*q*q*L*L)
check('positive vector inertia cannot induce scalar gradient by a vanishing quadratic mixing',a>0,b==0,C==0,a*C-b*b>0)
check('quartic stiff elimination',a!=0,2*a*x+b==0,4*a*(a*x*x+b*x)!=-b*b)
m=1.e-20
Rstar=1e-5/m
scale=(m*m*2.435e27)**(1/3)
print('eV, dimensionless radius, taper',scale,scale*Rstar,scale*Rstar*.01)
for qr in (1e4,1e6,1e8,scale*Rstar):
    r=qr/Rstar/scale
    print('qR, q/Lambda, 1/(q taper), q^2/Lambda^2, .7 static sign reversal coefficient',*(format(v,'.10g') for v in (qr,r,100/qr,r*r,2*84.41949157/344.709073/r**2)))
for g3,g4,v3,v4 in [(.02708128878,4.373285575e-7,.043920894,.00067591316),(.06908704380,1.028451070e-6,.054382025,.0010366150)]:
    print('time convention scales/Lambda nominal scalar3 scalar4 vector3 vector4',*(format(v,'.8g') for v in [g3**(-1/3),g4**(-1/6),v3**(-1/3),v4**(-1/6)]))
