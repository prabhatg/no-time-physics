"""Exact finite contact model. Spectra for the precision study use floating point."""
import itertools
import numpy as np
import sympy as s
from math import pi
from scipy.linalg import expm
# Two equal packets per cell in four mode labels. Include reversible channels.
rows=s.Matrix([[1,-2,1,0],[0,1,-2,1]])
probe=s.Matrix([[1,-1,0,0]])
print('transfers',rows.tolist(),'rank',rows.rank(),'add one transfer rank',rows.col_join(probe).rank())
D=s.Matrix([[1],[2],[3],[4]])
assert rows*D==s.zeros(2,1) and probe*D==s.Matrix([-1])
states=[s.Matrix(i) for i in itertools.product(range(3),repeat=4) if sum(i)==2]
def contact(r):
    moves=[r.row(i).T for i in range(r.rows)]
    return s.Matrix([[int(any(x-y==t or y-x==t for t in moves)) for y in states] for x in states])
def charge(V):
    return s.diag(*[x.dot(V) for x in states])
B=contact(rows)
X=contact(probe)
I=s.eye(len(states))
g=s.Rational(1,5)
G=2*I+g*B
P=charge(D)
H=charge(2*D-s.ones(4,1))+g*B
K=2*I
def comm(A,B):return A*B-B*A
assert all(comm(G,o).is_zero_matrix for o in (P,H,K))
assert H.is_positive_definite and G.is_positive_definite
assert not comm(G+g*X,H+g*X).is_zero_matrix
assert not comm(G+g*X,P).is_zero_matrix
assert comm(G+g*X,K).is_zero_matrix
print('states',len(states),'exchange edges',sum(B)//2,'G,H positive; closed commutators zero')
# include gX in both energy and angular generator when changing the contact.
print('added exchange max abs commutators P,H',max(map(abs,comm(G+g*X,P))),max(map(abs,comm(G+g*X,H+g*X))))
i=states.index(s.Matrix([0,2,0,0]))
j=states.index(s.Matrix([1,0,1,0]))
U=expm(-1j*float(pi/(2*g))*np.array(G,float))
print('transfer probability at pi/2g %.8f'%abs(U[j,i])**2)
assert abs(abs(U[j,i])**2-1)<1e-12
# smallest nonzero singular value after a weak calibrated exchange
for eps in [1,.1,.01,.001]:
    M=np.vstack([np.array(rows,float),eps*np.array(probe,float)])
    sigma=np.linalg.svd(M,compute_uv=False)[-1]
    print('eps %.3f sigma %.8f max error per residual %.5f'%(eps,sigma,1/sigma))
# Flow envelope. Atom and partner kinematics in dimensionless units.
for ratio in [10,100,1e6,1e9]:
    print('support M/m %.0f false_ppb %.6f paired_ppb 0'%(ratio,1e9/ratio))
# Deform a branch by a sextic, compare endpoint-only and integrated estimates.
q=s.symbols('q')
F=q**2/2+s.Rational(1,100)*q**6
dF=s.diff(F,q)
gap=F.subs(q,2)-F.subs(q,1)
assert s.integrate(dF,(q,1,2))==gap
print('sextic dispersion exact gap',gap,'endpoints ratio',s.cancel(2*gap/(dF.subs(q,1)+dF.subs(q,2))))
for n in [2,4,8,16,32,64,128,256,512]:
    # Composite Simpson quadrature exactly with rationals
    h=s.Rational(1,n)
    a=h/3*sum((1 if i in [0,n] else 4 if i%2 else 2)*dF.subs(q,1+i*h) for i in range(n+1))
    print('panels',n,'ratio error ppb %.9f'%float(10**9*(gap/a-1)))
# smooth positive dispersion rival: same measured velocity at each finite grid node
v=q+s.Rational(1,100)*s.prod((q-t)**2 for t in [1,s.Rational(3,2),2])
change=s.integrate(v-q,(q,1,2))
assert change>0
print('three velocities unchanged, extra integral',change)
