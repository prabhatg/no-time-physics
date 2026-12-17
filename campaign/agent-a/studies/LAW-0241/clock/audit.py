"""Certificates for fixed witnesses. Search is separate from verification."""
import json
from flint import arb as A, ctx
import numpy as np
from fractions import Fraction as F
import z3 as z
ctx.prec=192
Z=A(1)/10000
def emit(label,*xs):print(label,*(format(float(x),'.10g') for x in xs))
def evaluate(x,ratio=Z):
    q=[(-w).exp() for w in x]
    v=total=A(1)
    grad=[None]*len(q)
    for i in reversed(range(len(q))):
        grad[i]=-q[i]*v
        v=q[i]*v+ratio*total
        total+=v
    a,b=A(0),A(1)
    for i,r in enumerate(q):
        grad[i]*=a+b
        a,b=(a+b)*r,b+ratio*(a+b)
    assert total.overlaps(a+b)
    return total,grad
def numerical(x,r):
    # columns represent starting states
    n=len(x)
    L=np.zeros((n+1,n+1))
    for j,w in enumerate(x):
        L[j+1,j]=1
        L[j,j+1]=np.exp(-float(w))
    L-=np.diag(np.sum(L,axis=0))
    req=float(r)
    T=np.linalg.inv(np.eye(n+1)-L/req)
    L[:,n]=0
    hit=np.linalg.inv(np.eye(n+1)-L/req)[-1,0]
    return T[-1,0],1-hit,hit-T[-1,0],T[-1,0]*T[-1,-1]
for n in [1,8,32,128]:
    r=1e-4
    H=np.eye(n+1,k=1)+np.eye(n+1,k=-1)
    E,U=np.linalg.eigh(H)
    a=U[0]*U[-1]
    C=r*r/(r*r+(E[:,None]-E[None,:])**2)
    p=a@C@a
    assert 0<=p<=.5
    emit('n coherent speedCeiling',n,p,1/(1+Z)**n)
assert (1+Z)**128 > A(100)/99
for j,ints in json.load(open('witness.json')).items():
    n=int(j)
    assert n==len(ints) and min(ints)>=0
    x=[A(y)/10**10 for y in ints]
    W=sum(x)
    margin=A(1)/10**6
    d,grad=evaluate(x)
    # Tangent on sum y_i <= W - margin. m <= min partial_i
    m=grad[-1]-A(1)/10**11
    assert m<0 and all(m<g for g in grad)
    lo=d-sum(g*v for g,v in zip(grad,x))+m*(W-margin)
    assert lo>A(100)/99
    y=x[:-1]+[x[-1]+margin]
    assert evaluate(y)[0]<A(100)/99
    emit('n Wcenter, budget bracket +/-1e-6, tangent slack',n,W,lo-A(100)/99)
    emit('n pUniform pLast pCandidate',n,1/evaluate([W/n]*n)[0],1/evaluate([A(0)]*(n-1)+[W])[0],1/d)
    for ratio in [Z/10,Z,Z*10]:
        p,missing,revoked,both=numerical(y,ratio)
        assert abs(p-float(1/evaluate(y,ratio)[0]))<1e-9
        assert min(p,missing,revoked,both)>=-1e-10
        emit('n upperWitness z success missing revoked both',n,ratio,p,missing,revoked,both)
# Two-link records for the hidden-rate attack
def snapshot(q1,q2,a1,a2,rate):
    g=F(1);h=q2+F(rate)/a2
    f=q1*h+F(rate)/a1*(g+h)
    return tuple(x/(f+h+g) for x in (f,h,g))
for q1,q2 in [(F(1,4),F(1,8)),(F(1,8),F(1,4))]:
    a1=6/(1-2*q1)
    a2=4/(2-4*q2)
    assert q1*q2==F(1,32) and max(a1,a2)<=12
    assert snapshot(q1,q2,a1,a2,1)==(F(1,7),F(2,7),F(4,7))
    print('q1 q2 rates fast terminal',q1,q2,a1,a2,snapshot(q1,q2,a1,a2,5)[2])
def check(label,*cs,out=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*cs)
    assert (answer:=sol.check())==out
    print(label,answer)
a,b,u,v,t,r,p,h,q,w=z.Reals('a b u v t r p h q w')
check('balanced phase',a==b,a>=0,a+b<=1,p<=a*a+b*b,2*p>1)
check('reverse escape excludes perfection',r>0,t>0,p*(r+t)==r,p>=1)
check('last-only bias saturation',p==z.Q(1,2),r==1,t==z.Q(1,2),u==z.Q(1,2),p*(r+t+u)==r,out=z.sat)
check('inactive monotone',t>0,u>=v,v>0,u<=1,q*v==(t+u)*(1-v),q*u<(t+v)*(1-u))
check('plateau ramp',t>0,u>=v,v>0,u<=1,q*v==(t+u)*(1-v),q*u==(t+v)*(1-u),u!=v)
check('hidden-rate rival',a==12,b==z.Q(8,3),h==8,t==4, a*(1-2*z.Q(1,4))==6,b*(2-4*z.Q(1,8))==4,h*(1-2*z.Q(1,8))==6,t*(2-4*z.Q(1,4))==4,a!=h,out=z.sat)
for n in [10000,20000,1000000]:
    if n==10000:
        print('n=10000 finite affinity infeasible')
        continue
    ratio=A(n+10000)/(n-10000)
    Astar=n*ratio.log()
    p=ratio/(ratio+1)
    b=2*p-1
    assert (b*n).overlaps(A(10000)) and Astar>20000
    emit('ring n p affinity expected_steps information',n,p,Astar,A(n)/b,p*(1-p)/(n*b))
# Verification of first passage moment equation by implicit differentiation
import sympy as sy
r,l=sy.symbols('r l',positive=True)
m=1/(r-l)
v=(r+l)/(r-l)**3
assert sy.simplify((r+l)*m-2*l*m-1)==0
assert sy.simplify((r+l)*(v+m**2)-2*m-l*(2*(v+m**2)+2*m**2))==0
print('first and second passage moments verified')
