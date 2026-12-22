"""Exact Spin(10) quartet on 32 complex orbitals, using real signed permutations."""
from itertools import combinations
from collections import defaultdict
from functools import reduce
from math import gcd
import numpy as np
I=np.eye(32,dtype=np.int64)
def inv(a,b):
    return -1 if sum((b & ((1<<j)-1)).bit_count() for j in range(a.bit_length()) if a>>j&1)%2 else 1
def wedge(A,B):
    out=defaultdict(int)
    for i,v in A.items():
        for j,w in B.items():
            if not i&j: out[i|j]+=v*w*inv(i,j)
    return out
def act(M,A):
    out=defaultdict(int)
    for a,v in A.items():
        for j in range(32):
            if a>>j&1:
                b=a^(1<<j)
                for i in np.flatnonzero(M[:,j]):
                    d=1<<int(i)
                    if not d&b:
                        out[b|d]+=v*int(M[i,j])*inv(1<<j,b)*inv(d,b)
    return {i:v for i,v in out.items() if v}
def rotate(M,A):
    out=defaultdict(int)
    for a,v in A.items():
        b=0
        for j in range(32):
            if a>>j&1:
                i,=map(int,np.flatnonzero(M[:,j]))
                v*=int(M[i,j])*inv(b,1<<i)
                b|=1<<i
        out[b]+=v
    return dict(out)
gamma=[]
for j in range(5):
    a=np.zeros_like(I)
    for k in range(32):
        if not k>>j&1:a[k|1<<j,k]=inv(1<<j,k)
    gamma+=[a+a.T,a-a.T] # factors of i stripped from odd indices
for i,A in enumerate(gamma):
    assert np.array_equal(A@A,(-1)**i*I)
    for B in gamma[:i]:assert not np.any(A@B+B@A)
C=reduce(np.matmul,gamma[1::2])
even=[j for j in range(32) if j.bit_count()%2==0]
ix=np.ix_(even,even)
Q=defaultdict(int)
for i,A in enumerate(gamma):
    M=(C@A)[ix]
    assert np.array_equal(M,M.T) and (M!=0).sum()==16
    pair={(1<<(2*j))|(1<<(2*k+1)):int(M[j,k])*(1 if j<=k else -1)
          for j in range(16) for k in range(16) if M[j,k]}
    for a,v in wedge(pair,pair).items():Q[a]+=(-1)**i*v
d=reduce(gcd,Q.values())
Q={a:v//d for a,v in Q.items() if v}
assert Q and all(i.bit_count()==4 for i in Q)
for A,B in combinations(gamma,2):assert not act(np.kron((A@B)[ix],np.eye(2,dtype=int)),Q)
J=np.array([[0,1],[-1,0]])
for M in [J,[[0,1],[1,0]],[[1,0],[0,-1]]]:assert not act(np.kron(np.eye(16,dtype=int),M),Q)
assert rotate(np.kron(np.eye(16,dtype=int),J),Q)==Q
def dual(A):
    return {(2**32-1)^a:v*inv(a,(2**32-1)^a)*(-1)**(a.bit_count()*(a.bit_count()-1)//2) for a,v in A.items()}
assert dual(dual(Q))==Q
print('Clifford 10, Spin(10) generators 45, spin generators 3, time reversal and PH square passed')
print('quartet terms, gcd before reduction, norm squared, l1',len(Q),d,sum(v*v for v in Q.values()),sum(map(abs,Q.values())))
print('quadruple example',min(Q),Q[min(Q)])
for m in (2,4,8,16):
    cond=lambda n: ((2*m*m-2)*n%(48*m),(m+1)*n%(2*m))
    print('Z',2*m,'residues 16, 48, smallest positive',cond(16),cond(48),next(n for n in range(1,1025) if cond(n)==(0,0)))
