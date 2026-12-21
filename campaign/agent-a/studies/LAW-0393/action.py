"""Same-action tests and exact moment-matched integer populations."""
from fractions import Fraction as F
from math import cos,sin,pi,sqrt
import numpy as np
import sympy as sp
from flint import arb as A,ctx
ctx.prec=140
def report(tag,x,scale=10**9):
    i=int((x*scale).lower().floor().unique_fmpz())
    j=int((x*scale).upper().ceil().unique_fmpz())
    print(tag,'[%d,%d]/%d'%(i,j,scale))
def arb(f):return A(f.numerator)/f.denominator
def response(pop,q,sphere):
    total=sum(pop)
    y=A(0)
    for g in pop:
        t=A.pi()*q*(1-1/arb(g)**2).sqrt() if g>1 else A(0)
        z=t.sin()/t if g>1 and sphere else (2+t.cos())/3
        y+=arb(g)*z
    return y/arb(total)
def test(pop,rival):
    assert len(pop)==len(rival) and sum(pop)==sum(rival)
    for v in [pop,rival]:
        assert min(v)>=1 and 3*sum(x-1/x for x in v)==sum(v)
        print('shells N, energy, inverse energy, M4',len(v),sum(v),sum(1/x for x in v),sum(x*(1-1/x**2)**2 for x in v)/sum(v))
    for q in (1,2,3,4):
        for sphere in (True,False):
            a,b=(response(p,q,sphere) for p in (pop,rival))
            report('pi*%d sphere=%s A'%(q,sphere),a)
            report('B',b)
            report('half gap',abs(a-b)/2)
test([F(1)]*15+[F(2)]*6,[F(9,8)]*20+[F(9,2)])
test([F(1)]*2+[F(3,2)]*2,[F(1),F(8,7),F(8,7),F(12,7)])
# Construct exact same-count populations through arbitrary low moments.
for m in (1,2,3,5,8):
    gam=list(map(sp.Integer,range(1,m+4)))
    M=sp.Matrix([[1]*len(gam)]+[[g*(1-1/g**2)**j for g in gam] for j in range(m+2)])
    assert M.det()!=0
    z=M[:-1,:].nullspace()[0]
    c=sp.ones(len(gam),1)
    c[0]=sum(2*g-3/g for g in gam[1:])
    t=min(x/abs(y) for x,y in zip(c,z) if y)/2
    a,b=c+t*z,c-t*z
    d=sp.ilcm(*(x.q for x in list(a)+list(b)))
    a,b=d*a,d*b
    assert min(a)>0 and min(b)>0 and M[:-1,:]*(a-b)==sp.zeros(m+2,1)
    assert (M[-1,:]*(a-b))[0]!=0 and (M[1,:]*a)[0]==3*(M[2,:]*a)[0]
    print('m',m,'a',list(a),'b',list(b))
# Uniform, radial boundary, or unit diagonal with cross gradients.
for N in (12,64,256):
    q=np.eye(N,N+1,1)-.5*np.eye(N,N+1)
    mode=.5**np.arange(N+1)
    D=mode@mode
    for model in ['count','layer','cross']:
        K=np.eye(N+1)
        if model=='layer':K[0,0],K[1,1]=15/16,5/4
        if model=='cross':
            K[0,1]=K[1,0]=1/128
            K[1,2]=K[2,1]=-4/128
        assert abs(mode@K@mode-D)<1.e-14
        m=np.linalg.eigvalsh(q@np.linalg.solve(K,q.T))
        assert .25<m.min()<m.max()<2.25
        W=D*np.linalg.inv(K)[0,0]-1
        G=D*np.linalg.inv(q.T@q+2*K)[0,0]
        print(N,model,'W, G2, partner edges','%.10f %.10f %.7f %.7f'%(W,G,m.min(),m.max()))
for b in (2,3,4,9):
    print('regular count b, W, blocked b',b,F(1,b-1),b*b)
