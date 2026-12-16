"""First-order differential operator equalities on the spin-zero mass shell.
Represent each generator by (vector field, multiplication), stripping i from K and J."""
import sympy as s
p=s.symbols('p:3',real=True)
m=s.Symbol('m',positive=True)
H=s.sqrt(sum(x*x for x in p)+m*m)
I=s.eye(3)
zero=s.zeros(4,1)
def field(v,c):
 return v.col_join(s.Matrix([c]))
def mul(c):
 return field(s.zeros(3,1),c)
P=[mul(x) for x in p]
K=[field(I[:,i]*H,x/(2*H)) for i,x in enumerate(p)]
J=[field(I[:,i].cross(s.Matrix(p))*-1,0) for i in range(3)]
def bracket(A,B):
 return B.jacobian(p)*A[:3,:]-A.jacobian(p)*B[:3,:]
def eps(V,i,j):
 return sum((s.LeviCivita(i,j,k)*V[k] for k in range(3)),zero)
def eq(A,B):
 assert all(s.simplify(x)==0 for x in (A-B))
N=0
for i in range(3):
 eq(bracket(K[i],mul(H)),P[i])
 eq(bracket(J[i],mul(H)),zero)
 N+=2
 for j in range(3):
  eq(bracket(K[i],K[j]),-eps(J,i,j))
  eq(bracket(J[i],J[j]),eps(J,i,j))
  eq(bracket(J[i],K[j]),eps(K,i,j))
  eq(bracket(J[i],P[j]),eps(P,i,j))
  eq(bracket(K[i],P[j]),mul(H*int(i==j)))
  N+=5
print(N,'external commutator identities including divergence terms')
