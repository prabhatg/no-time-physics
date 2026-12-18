from itertools import permutations,product,combinations
from functools import cache
from fractions import Fraction as F
import numpy as np
import z3
def parity(p):
    return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))

# Independent five-slot mixed determinant with old external row and column.
# Exact Gaussian integer entries, no floating linear algebra.
P=list(permutations(range(4)))
Q=[np.array(q,dtype=complex) for q in [
    [[0,1j],[1j,0]],[[0,1],[-1,0]],[[1j,0],[0,-1j]],[[1,0],[0,1]]]]
Z=np.zeros((2,2),complex)
g=[np.block([[Z,q],[q.conjugate().T,Z]]) for q in Q]
def det(A):
    # Here maximum |A_ij| is 6, so Gaussian-integer arithmetic stays exact.
    v=0j
    for p in P5:
        x=parity(p)
        for i,j in enumerate(p):
            x*=A[i,j]
            if x==0:break
        v+=x
    return v
P5=list(permutations(range(5)))
@cache
def ext(a,b,k):
    # Integrate leaf sources by Schur. Sample k of 3 second derivatives.
    M=np.zeros((5,5),complex)
    M[:4,:4]=2*k*np.eye(4)
    vals=np.zeros((4,4),complex)
    for i,j in product(range(4),repeat=2):
        M[4,:4]=-g[a][i,:];M[:4,4]=g[b][:,j]
        vals[i,j]=det(M)
    return vals
S=np.zeros((4,4),complex)
for p,q in product(P,repeat=2):
    for j in (1,2,3):
        W=g[p[j]]@g[q[j]]+g[q[j]]@g[p[j]]
        if not np.any(W):break
        assert np.array_equal(W,2*np.eye(4))
    else:
        m=sum((-1)**(3-sum(bits))*ext(p[0],q[0],sum(bits)) for bits in product([0,1],repeat=3))
        S-=parity(p)*parity(q)*m
assert np.array_equal(S,-1152*np.eye(4))
coef=F(int(S[0,0].real),120**2)
print('mixed determinant',int(S[0,0].real),'transfer',coef)
# Haar traces of two independent SU(2) factors, signed coordinate rule order two.
pts=[1,-1]+[0]*6
w2=F(sum(4*(x+y)**2 for x,y in product(pts,repeat=2)),64)
assert w2==2
print('Haar trace square',w2)
for N in [4,6,8,10,12]:
    L=N//2
    # x-increasing ring, one marked radial link in any allowed interaction.
    # A root on either end of a marked edge is represented. Other roots
    # cannot cover that mark with a volume determinant.
    marked=set()
    line=[(k,0,0,0) for k in range(N)]
    def edge(x,y):return tuple(sorted([x,y]))
    for k in range(N):marked.add(edge(line[k],line[(k+1)%N]))
    stars=[]
    for i in range(0,N,2):
        a=line[i]
        for signs in product((-1,1),repeat=4):
            leaves=[tuple((x+(signs[j] if t==j else 0))%N for t,x in enumerate(a)) for j in range(4)]
            for root in [a]+leaves:
                support=set(edge(root,y) for y in [a]+leaves if y!=root)
                if support & marked:
                    assert len(support & marked)==1
                    stars.append((a,root,signs,support))
    assert len(stars)==32*L
    sol=z3.Solver()
    ts=z3.BoolVector('terms',len(stars))
    for key in set.union(*(s[3] for s in stars)):
        bits=[t for t,s in zip(ts,stars) if key in s[3]]
        if key in marked:sol.add(z3.PbEq([(x,1) for x in bits],1))
        else:
            v=bits[0]
            for x in bits[1:]:v=z3.Xor(x,v)
            sol.add(z3.Not(v))
    sol.push()
    sol.add(z3.Or([t for t,(a,root,signs,sup) in zip(ts,stars) if root!=a]))
    assert sol.check()==z3.unsat
    print('old root at N',N,'unsat')
    sol.pop()
    sol.add(*[t==(a==root and signs[1:]==(1,1,1)) for t,(a,root,signs,sup) in zip(ts,stars)])
    assert sol.check()==z3.sat
    print('positive spectators at N',N,'sat')
    # Permutation signs of two one-way cycles and two directions per flavor
    sg=parity(list(range(1,L))+[0])
    result=sg*(8*coef)**L*2*(-2)*w2
    assert result==8*F(16,25)**L
    print('line N, strength',N,result)
