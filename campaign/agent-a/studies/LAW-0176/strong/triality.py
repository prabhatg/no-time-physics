"""The sampler knows spacetime coordinates. The GF(3) decoder sees the Hasse diagram only."""
import numpy as np
from itertools import combinations
from collections import Counter
from math import comb
from fractions import Fraction as F

def graph(R):
    L=R & ((R.astype(int)@R.astype(int))==0)
    return [tuple(int(j) for j in np.flatnonzero(row)) for row in L]

def sample(d,rng,n=24):
    t=np.sort(rng.uniform(-1,1,n))
    t=np.sign(t)*(1-(1-abs(t))**(1/d))
    r=(1-abs(t))*rng.random(n)**(1/(d-1))
    x=rng.standard_normal((n,d-1))
    x=x*(r/np.linalg.norm(x,axis=1))[:,None]
    t=np.r_[-1,t,1]
    x=np.vstack([np.zeros(d-1),x,np.zeros(d-1)])
    R=(t[None,:]-t[:,None])>np.linalg.norm(x[None,:,:]-x[:,None,:],axis=2)
    assert not np.any((R.astype(int)@R.astype(int)>0)&~R)
    return graph(R)

def grid(m,n):
    P=[(i,j) for i in range(m+1) for j in range(n+1)]
    return graph(np.array([[a<=c and b<=d and (a,b)!=(c,d) for c,d in P] for a,b in P]))

def score(G):
    E={(i,j):k for k,(i,j) in enumerate((i,j) for i,row in enumerate(G) for j in row)}
    T=[]
    for i,row in enumerate(G):
        for j,k in combinations(row,2):
            for l in sorted(set(G[j])&set(G[k])):
                p=np.zeros(len(E),dtype=np.int32)
                p[[E[i,j],E[j,l]]]=1
                p[[E[i,k],E[k,l]]]=-1
                T.append(p)
    basis={}
    def reduce(v):
        v=v%3
        for i,w in basis.items():v=(v-v[i]*w)%3
        return v
    for t in T:
        x=reduce(t)
        if x.any():
            i=np.flatnonzero(x)[0]
            basis[i]=(x*x[i])%3
            assert basis[i][i]==1
    assert all(not reduce(t).any() for t in T)
    # Dynamic program on path classes. Class sums update by adding one oriented link.
    paths=[Counter() for _ in G]
    paths[0][(0,bytes(len(E)))]=1
    for i,row in enumerate(G):
        for j in row:
            for (n,v),a in paths[i].items():
                x=np.frombuffer(v,dtype=np.uint8).astype(np.int32)
                x[E[i,j]]+=1
                paths[j][(n+1,reduce(x).astype(np.uint8).tobytes())]+=a
    P=paths[-1]
    bylen=Counter()
    byclass=Counter()
    for (n,v),a in P.items():
        bylen[n]+=a
        byclass[v]+=a
    def pairs(A):return sum(comb(a,2) for a in A.values())
    count=sum(P.values())
    den=comb(count,2)
    equal=pairs(bylen)
    return len(E),len(T),len(basis),len(E)-len(G)+1-len(basis),count,den,den-pairs(byclass),equal,equal-pairs(P)
if __name__=='__main__':
    print('edges tiles rank free-dim paths pairs forbidden equal forbidden-equal')
    for m,n in [(1,1),(1,2),(2,2),(4,4)]:
        data=score(grid(m,n))
        assert data[2:5]==(m*n,0,comb(m+n,n)) and data[6]==0
        print(m,n,*data)
    hexa=[(1,2),(3,),(4,),(5,),(5,),()]
    print('six-cycle',*score(hexa))
    assert score(hexa)[8]==1
    with open('orders.dat','w') as out:
        for d in (2,4):
            rng=np.random.default_rng(176300+d)
            allrows=[]
            for r in range(32):
                G=sample(d,rng)
                v=score(G)
                allrows.append(v)
                bits=''.join('1' if j in G[i] else '0' for i,j in combinations(range(len(G)),2))
                print(d,r,*v,bits,file=out)
            totals=np.sum(allrows,0)
            print('dimension',d,*totals)
            for k in [5,7]:
                eligible=[F(int(v[k+1]),int(v[k])) for v in allrows if v[k]]
                print('eligible, pooled fraction, unweighted mean, SD across eligible orders',len(eligible),F(int(totals[k+1]),int(totals[k])), '%.7f %.7f'%(float(sum(eligible)/len(eligible)),np.std(list(map(float,eligible)),ddof=1)))
            print('all zero in every probe',sum(v[5]>0 and v[5]==v[6] for v in allrows))
