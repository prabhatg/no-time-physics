"""Independent spin-3/2 realization, no spacetime curvature contraction."""
from gravity import *
ii=s.I
p=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-ii],[ii,0]]),s.diag(1,-1)]
J=[s.kronecker_product(s.Matrix(3,3,lambda i,j:-ii*eps(l,i,j)),I(2))+
   s.kronecker_product(I(3),p[l]/2) for l in range(3)]
sigma=p[0].row_join(p[1]).row_join(p[2])
basis=[]
for k in range(3):
    basis.append(ii*rt/2*s.Matrix.vstack(*[int(i==k)*I(2)-p[i]*p[k]/3 for i in range(3)]))
for h in H:
    basis.append(s.Matrix.vstack(*[sum((h[i,j]*p[j] for j in range(3)),s.zeros(2)) for i in range(3)])/2)
for v in basis:
    eq(sigma*v,s.zeros(2));eq(sum((l*l*v for l in J),s.zeros(6,2)),15*v/4)
eq(s.Matrix(8,8,lambda i,j:s.trace(basis[i].H*basis[j])),I(8))
for n,t in enumerate(H):
    Q=-s.Rational(2,3)*sum((t[i,j]*J[i]*J[j] for i,j in product(range(3),repeat=2)),s.zeros(6))
    A=s.Matrix(8,8,lambda i,j:s.trace(basis[i].H*Q*basis[j])).applyfunc(s.expand)
    eq(A,red(t))
    print('quadrupole',n,'exact projection passed')
print('two spectators times spin 3/2, all five symmetric traceless components')
