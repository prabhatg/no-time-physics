"""Exact integer majorant for arbitrary complex input, all 24 fixed kernels."""
from math import comb
import json
import numpy as np
from fractions import Fraction as Q
from shared import get
from common import intervals
D=10**6
def propagate(Y,src,reverse=False):
    n=len(Y)
    order=range(n)
    if reverse:order=reversed(order)
    x=[0]*n
    for i in order:
        terms=Y[i]
        t=sum(int(terms[j])*x[int(j)] for j in np.flatnonzero(terms))
        x[i]=src[i]+(t+D-1)//D
    return x

def check(d,n,R,K,w,label):
    E=Q(3,100)
    def layer(j):
        z=E*sum(c*comb(j,i)*E**i*(1-E)**(j-i)
                for i,c in enumerate(w) if i<=j)
        return int(-((-D*abs(z))//1))
    Y=np.array([layer(j) for j in range(int(K.max())+1)],dtype='int64')[K]*R
    assert not np.any(np.tril(Y))
    ones=[D]*n
    a=propagate(Y.T,ones)
    b=propagate(Y,ones,True)
    M,N=[(max(x)+D-1)//D for x in [a,b]]
    rec,=[s.split() for s in open('verify.log') if s.startswith(f'{d} {n} {label} vertex')]
    assert [M,N]==list(map(int,rec[-5:-3]))
    # both orientations via row sums of S^t S and SS^t
    U=min(max(propagate(Y,a,True)),max(propagate(Y.T,b)))
    reject=1-Q(U,M*N*D)
    assert reject>0
    print(d,n,label,'M,N',M,N,'discard_ppm',int(reject*D),
          'triple_battery_ppm',int(2*reject*D))
    best=Q(0)
    for H in (Y,Y.T):
        z=ones
        forward=(H is Y)
        for i in range(4):
            mid=propagate(H,z,forward)
            new=propagate(H.T,mid,not forward)
            if i==3:
                cost=max(Q(t,M*N*u) for t,u in zip(new,z))
                if 1-cost>best:
                    best=1-cost
                    out=[d,n,label,forward,z,mid,new]
            z=new
    print(json.dumps(out),file=proof)
    print(d,n,label,'weighted discard_ppm',int(best*D))
    return reject,best

import sys
proof=open(sys.argv[1],"w")
results=[]
for d,u,c,data in json.load(open('witness.json')):
    for n,*_ in data:
        _,R=get(d,n,0)
        K=intervals(R)
        for label,row in zip(('BD','U','C'),([2,-4,2] if d==2 else [1,-9,16,-8],u,c)):
            results.append(check(d,n,R,K,list(map(Q,row)),label))
assert len(results)==24
print('minimum discard ppm',int(min(r[0] for r in results)*D))
print('minimum weighted ppm',int(min(r[1] for r in results)*D))
