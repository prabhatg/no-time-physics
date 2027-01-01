"""LAW-0510. Exact local history sums, compensated doublet and harmonic vacuum overlap."""
import os
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from itertools import product, permutations
from math import pi, exp, log, sqrt
import numpy as np
from scipy.linalg import eigh, solve, cholesky
alpha=1/137.035999206
q=8
gamma=4*pi*alpha/q**2
u4=5*gamma**2
def cost(z):
    return F(1,2) if abs(z)==8 else F(int(z!=0))
def ring(mask):
    v=[8*x for x in mask]
    E=sum(map(cost,v))
    coeff=F()
    for orient in (-1,1):
        for p in permutations(range(4)):
            w=v.copy()
            val=F(1)
            for i,e in enumerate(p):
                w[e]+=orient
                w[(e+1)%4]-=orient
                if i<3:
                    gap=sum(map(cost,w))-E
                    assert gap>0
                    val/=gap
            assert w==v
            coeff+=val
    return coeff
classes={}
for mask in product([0,1,-1],repeat=4):
    coeff=ring(mask)
    n=sum(x!=0 for x in mask)
    assert classes.setdefault(n,coeff)==coeff
assert classes[0]==5 and classes[1]==F(212,27)
print('81 signed corner backgrounds, 48 orders each, K by number occupied',*classes.values())
chi=float(classes[1]/classes[0])
t=F(1)
for z in range(1,q):
    t/=cost(q-z)+cost(z)-cost(q)
eta=u4*5/float(t)
print('t8 coefficient',t,'u4 %.10g eta %.10g'%(u4,eta))
# Second-order bond energies, linear size of the endpoint dressing and contact.
def shift(x,y):
    return -sum(F(1,cost(x+sg)+cost(y-sg)-cost(x)-cost(y)) for sg in [1,-1])
a,b,d=shift(0,0),shift(q,0),shift(q,q)
C=a+d-2*b
assert (a,b,d,C)==(-1,-F(4,3),-2,-F(1,3))
for x,y in product([0,q,-q],repeat=2):
    occupied=(x!=0)+(y!=0)
    assert shift(x,y)==a+(b-a)*occupied+(occupied==2)*C
merged=6*(shift(2*q,0)-a)
single=6*(b-a)
print('bond shifts',a,b,d,'contact',C,'isolated',single,'adjacent pair',2*single+C,'merged',merged)
print('contact/t8 at .05 %.5g local leakage per bond at .05 %.7f'%(
   float(abs(C)/t)/.05**6,2*(.05/1.5)**2))
# Restricted edge, two pinned flux paths of 4 each from endpoints to a compensator.
# Exact parity reduction gives tridiagonal odd block with a squared off-diagonal
# r^2 on each link, even block with 2*r^2 on its first link then r^2.
getcontext().prec=75
def doublet(L,r):
    def eig(odd):
        def diagonal(n):
            f=cost(4+n)+cost(4-n)
            return D(f.numerator)/D(f.denominator)+D(str(u4))*r**4*n*n/2
        A=list(map(diagonal,range(int(odd),L+1)))
        def positive(x):
            z=A[0]-x
            for j,v in enumerate(A[1:]):
                if z<=0:return False
                z=v-x-r*r*(1+int(j==0 and not odd))/z
            return z>0
        lo,hi=D('.1'),D('.8')
        assert positive(lo) and not positive(hi)
        for _ in range(198):
            mid=(hi+lo)/2
            if positive(mid):lo=mid
            else:hi=mid
        return (hi+lo)/2
    d=(eig(True)-eig(False))/2
    assert d>0
    return d
for z in ['.005','.01','.02','.025','.04','.05']:
    r=D(z)
    d=doublet(18,r)
    assert abs(d-doublet(24,r))<D('1e-25')*d
    print('edge r',z,'half %.10g scaled %.9f ratio %.9f'%(d,d/r**8,d/(r**8*D(t.numerator)/D(t.denominator))))
# Periodic graph, unit-positive orientation, n = 3x number of sites.
# A compensator at floor(L/2) in y,z and -floor(L/2) in x restores symmetry on odd tori.
def vacuum(L):
    sites=np.array(list(product(range(L),repeat=3)))
    N=len(sites)
    ids=np.arange(N)
    def plus(s,j):
        y=s.copy()
        y[:,j]+=1
        return np.ravel_multi_index((y%L).T,(L,L,L))
    Dv=np.zeros((N,3*N))
    C=np.zeros((3*N,3*N))
    vertices=[]
    for i in range(3):
        j=(i+1)%3
        a,b=plus(sites,i),plus(sites,j)
        Dv[ids,3*ids+i]=1
        Dv[a,3*ids+i]=-1
        C[3*ids+i,3*ids+i]=1
        C[3*ids+i,3*a+j]=1
        C[3*ids+i,3*b+i]=-1
        C[3*ids+i,3*ids+j]=-1
        vertices.append(np.stack([ids,a,b,plus(sites[a],j)],axis=1))
    corners=np.stack(vertices,axis=1).reshape(-1,4)
    assert not np.any(C@Dv.T)
    H=np.kron(np.ones((N,N))/N,np.eye(3))
    base=C.T@C+Dv.T@Dv+H
    a,b=0,L**2
    c=np.ravel_multi_index((L-L//2,L//2,L//2),(L,L,L))
    phi=np.zeros(N)
    phi[a],phi[b]=1,-1
    unit=np.eye(3*N)[0]
    assert np.array_equal(Dv@unit,phi)
    inv=np.linalg.inv(Dv@Dv.T+1/N)-1/N
    h=unit-Dv.T@(inv@phi)-H@unit
    assert np.linalg.norm(Dv@h)+np.linalg.norm(H@h)<1e-11
    def Q(x):
        out=np.zeros(N)
        out[x]=q
        out[c]=-q
        return out
    bias=u4/2*(Q(a)@inv@Q(a)-Q(b)@inv@Q(b))
    def stamp(x):
        return ((corners==x).any(axis=1))
    def prec(x):
        act=stamp(x)|stamp(c)
        assert act.sum()==24
        d,U=eigh(base+(chi-1)*C[act].T@C[act])
        assert min(d)>0
        return (U*np.sqrt(d))@U.T,.5*np.log(d).sum()
    X,x=prec(a)
    Y,y=prec(b)
    M=(X+Y)/2
    Z=exp((x+y)/4-np.log(np.diag(cholesky(M))).sum())
    W=exp(-pi*alpha*(h@solve(M,h,assume_a='pos')))
    lam=(4*np.sin(pi*sites/L)**2).sum(axis=1)
    G=2/(3*N)*np.sum(1/np.sqrt(lam[1:]))
    # Verify the same edge variance with FFT, removing longitudinal and harmonic pieces.
    four=np.fft.fftn(h.reshape(L,L,L,3),axes=(0,1,2)).reshape(N,3)
    assert abs(G-(abs(four[1:])**2/np.sqrt(lam[1:,None])).sum()/N)<1e-10
    if L%2:assert abs(bias)<1e-15
    B=exp(-log(chi)**2/4-pi*alpha*(.5+7/(6*L)))
    assert 1>=Z*W>=B>.93
    print('L',L,'W0 %.8f D %.8f W %.8f DW %.8f lower %.8f eta %.8f bias_over_t8_at_.05 %.6f'%(
        exp(-pi*alpha*G),Z,W,Z*W,B,eta/(Z*W),abs(bias)/(float(t)*.05**4)))
for L in (4,5,6):
    vacuum(L)
