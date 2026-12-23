"""Exact finite distributions and two-replica exchange. No hardware data."""
from collections import Counter
from fractions import Fraction
from math import sqrt,fsum,log,ceil,exp
import numpy as np
def power(vals,n):
    d=Counter({tuple([0]*len(vals[0])):1})
    for _ in range(n):
        q=Counter()
        for a,p in d.items():
            for x in vals:q[tuple(t+u for t,u in zip(a,x))]+=p
        d=q
    return d
def vis(d,h):
    return fsum(sqrt(a*d[tuple(i+j for i,j in zip(x,h))]) for x,a in d.items())/sum(d.values())
def moments(v):
    a=np.array(v,dtype=int)
    return list(map(int,a.sum(axis=0))), (a.T@a).tolist()
A=[(q,) for q in [1,2,5,11,13,18]]
B=[(q,) for q in [0,1,8,11,13,17]]
assert moments(A)==moments(B)
assert Counter(a[0]-b[0] for a in A for b in A)==Counter(a[0]-b[0] for a in B for b in B)
print('Bloom mean',Fraction(sum(i for i, in A),6),'variance',sum((Fraction(x)-Fraction(25,3))**2 for x, in A)/6)
for n,k in [(1,5),(3,5)]:
    print('Bloom copies',n,'shift',k,'A %.10f B %.10f'%tuple(vis(power(s,n),(k,)) for s in [A,B]))
def test(name,A,B,alln):
    assert moments(A)==moments(B)
    for f in [lambda x,y:x,lambda x,y:y,lambda x,y:x+y]:
        assert Counter(f(*u) for u in A)==Counter(f(*u) for u in B)
    for n in alln:
        a,b=power(A,n),power(B,n)
        for k in range(1,5*n+1):
            for h in [(k,0),(0,k)]:assert abs(vis(a,h)-vis(b,h))<1e-12
        print(name,'copies',n,'axial %.8f %.8f mixed A %.8f B %.8f'%(vis(a,(1,0)),vis(a,(0,1)),vis(a,(1,-1)),vis(b,(1,-1))))
    a,b=power(A,1),power(B,1)
    v,u=vis(a,(1,-1)),vis(b,(1,-1))
    assert u==0
    def density(w):return np.array([[1.,w],[w,1.]])/2
    rho=np.kron(density(v),density(v))
    idx=np.array([0,1,1,2])
    joint=rho*(idx[:,None]==idx[None,:])
    X=np.zeros((4,4));X[1,2]=X[2,1]=1
    swap=np.eye(4)[[0,2,1,3]]
    assert np.allclose(joint,(np.eye(4)+v*v*X)/4)
    assert abs(np.trace(joint@swap)-(1+v*v)/2)<1e-12
    gap=np.trace(X@joint)
    assert abs(gap-v**2/2)<1e-12
    # Mean of X in [-1,1], size and missed detection each <=exp(-n*gap^2/8).
    cut=gap/2;N=ceil(8*log(100)/gap**2)
    print('ideal pairs',N,'threshold %.10f error bound %.10f'%(cut,exp(-N*gap**2/8)))
test('six',[(0,3),(0,4),(1,2),(1,3),(2,0),(4,1)],[(0,2),(0,3),(1,3),(1,4),(2,1),(4,0)],[1])
A=[(-2,0),(-2,1),(-1,-2),(-1,0),(1,0),(1,2),(2,-1)]
B=[(x,-y) for x,y in A]
assert all(min(x+3,y+3,4-x-y)>0 for x,y in A+B)
test('reflection',A,B,[1,2,4,8])
