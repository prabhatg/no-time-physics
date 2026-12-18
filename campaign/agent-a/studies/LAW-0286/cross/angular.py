import numpy as np
from itertools import permutations, product
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
q=[I,1j*X,1j*Y,1j*Z]
o=np.zeros((2,2))
g=[np.block([[o,a],[a.conj().T,o]]) for a in q]
e=[np.block([[a,o],[o,o]]) for a in q]+[np.block([[o,o],[o,a]]) for a in q]
def sgn(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
eps=np.zeros((4,)*4,dtype=int)
for p in permutations(range(4)):eps[p]=sgn(p)
B=np.zeros((4,4,4,4),complex)
for a,b,c,d in permutations(range(4)):
    B[c,d]-=eps[a,b,c,d]*(g[a]@g[b])/2
T=np.einsum('cdij,ajk,rkl,bli->abcdr',B,g,e,g,optimize=True)
assert np.array_equal(T,T.real.astype(int))
T=T.real.astype(int)
C=np.einsum('abcdr,cdabs->rs',T,T)
print(C)
want=np.zeros((8,8),int)
want[0,0]=want[4,4]=192
assert np.array_equal(C,want)
# Also check the Haar identification for any linear or conjugate entries.
assert np.array_equal(-B[0,1],g[2]@g[3])
H=np.vstack([q,[-a for a in q]]).reshape(8,4)
for U,V in product([H,H.conj()],repeat=2):
    assert np.array_equal((U.T @ (2*H@H.conj().T) @ V),8*(U.T@V))
print('Haar identification for all linear and conjugate entries verified')
from fractions import Fraction
assert Fraction(192,2**2*2**2*30**2)==Fraction(1,75)
print('per permitted lift 1/75')
import z3
def check(tag,want,*claims):
    sol=z3.Solver()
    sol.add(*claims)
    assert sol.check()==want
    print(tag,want)
for name,W in [('angular',C)]:
    a=z3.Reals('a0 a1 a2 a3 a4 a5 a6 a7')
    b=z3.Reals('b0 b1 b2 b3 b4 b5 b6 b7')
    form=sum(int(W[i,j])*a[i]*b[j] for i,j in product(range(8),repeat=2))
    check(name+' identity',z3.unsat,form!=48*((2*a[0])*(2*b[0])+(2*a[4])*(2*b[4])))
    check('independent lift rival',z3.sat,form!=48*2*(a[0]+a[4])*2*(b[0]+b[4]),
          *[v==int(i==0) for i,v in enumerate(a)],*[v==int(i==4) for i,v in enumerate(b)])
i,j,k,l,m,n=z3.Ints('i j k l m n')
constraints=[z3.And(t>=0,t<=1) for t in [i,j,k,l]]
constraints.extend([i==j,i+k+2*m==4,j+l+2*n==4])
check('lift mismatch at remaining partners',z3.unsat,*constraints,z3.Or(k!=i,l!=j))
check('consistent lift witness',z3.sat,*constraints,i==1,m==1,n==1)
