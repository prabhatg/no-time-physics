"""Exact Clifford checks in two bases, plus real reductions."""
from sympy import Matrix,eye,I,kronecker_product as kron,trace,zeros
from itertools import product
from math import comb
import z3

X,Y,Z=Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),Matrix.diag(1,-1)
A=[kron(X,P) for P in (X,Y,Z)]
B=kron(Z,eye(2))
for i,H in enumerate(A+[B]):
    assert H.H==H
    for j,G in enumerate(A+[B]):assert H*G+G*H==(2 if i==j else 0)*eye(4)
basis=A+[I*A[i]*A[j] for i in range(3) for j in range(i)]
for i,H in enumerate(basis):
    assert trace(H)==0
    for j,G in enumerate(basis):assert trace(H*G)==4*int(i==j)
def O(x):
    return A[0]**x[0]*A[1]**x[1]*A[2]**x[2]
G=[zeros(8) for _ in range(3)]
P=list(product([0,1],repeat=3))
for k,p in enumerate(P):
    assert O(p).H*B*O(p)==(-1)**sum(p)*B
    for i in range(3):
        q=list(p)
        q[i]^=1
        eta=(-1)**sum(p[:i])
        assert O(p).H*A[i]*O(q)==eta*eye(4)
        G[i][k,P.index(tuple(q))]=eta
for i,H in enumerate(G):
    for j,F in enumerate(G):
        assert H*F+F*H==(2 if i==j else 0)*eye(8)
C=-I*G[0]*G[1]*G[2]
assert C.H==C and trace(C)==0 and C*C==eye(8)
assert all(C*H==H*C for H in G)
assert C.eigenvals()=={-1:4,1:4}
print('Clifford 4 spin traces, 8 parity sites, 24 links, folded chirality multiplicities 4+4')
for n in range(2,20):
    def coeff(k):return sum(comb(k,i)**2*comb(2*i,i) for i in range(k+1))
    assert n*n*coeff(n)==(10*n*n-10*n+3)*coeff(n-1)-9*(n-1)**2*coeff(n-2)
print('18 direct multinomial controls')
def check(msg,*args):
    s=z3.SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==z3.unsat
    print(msg,'unsat')
u,v,w,j,m,h,D=z3.Reals('u v w j m h D')
check('group',u>=0,v>=0,w>=0,m>0,j==m+u+v+w,
      u*(1-u)+v*(1-v)+w*(1-w)>=j)
T,R,S,I1,I2,U,V=z3.Reals('T R S I1 I2 U V')
check('fourth moment',U==m*I1+V+2*I2,R-2*U==I1-V,2*I2!=R-U-(m+1)*I1)
check('IBP yy',D==u*(1-u)*(j-5*v*(1-v)),
      D-u*(1-u)*((1-2*v)*j-5*v*(1-v))!=2*u*(1-u)*v*j)
b,s=z3.Reals('b s')
check('count obstruction',b>=0,s>=0,b+s>0,I2>0,I1>2*I2,
      4*b*(I1-2*I2)+s*(I1+I2)<=0)
check('magnetic sign',I2>0,I1>2*I2,T>2*I1,
      (2*T-I1)/6<=(I1+I2)/6)
check('Einstein ratio',I1>2*I2,I2>0,3*I1>=6*(I1-I2))
check('binomial tail induction',m>=0,(2*m+1)**2*(m+2)>(2*m+2)**2*(m+1))
check('over unit',u>1,m>0,v>0,m<(u-1)*v,u*v<=m+v)
check('positive density',u>0,v>=0,v<1,w>0,u*(1-v)*w<=0)
