"""An independent exact check of the two trace contractions in model.py."""
from sympy import I,Matrix,eye,zeros,trace,kronecker_product,diag
from itertools import combinations
pauli=(Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1))
g=[kronecker_product(pauli[0],s) for s in pauli]+[kronecker_product(pauli[2],eye(2))]
N=kronecker_product(I*pauli[1],eye(2))
for i,a in enumerate(g):
 assert a.H==a and N*a*N.H==-a
 for j,b in enumerate(g): assert a*b+b*a==2*int(i==j)*eye(4)
basis=[(eye(4),1,zeros(4,1),zeros(4))]
basis.extend((g[i],0,eye(4)[:,i],zeros(4)) for i in range(4))
for i,j in combinations(range(4),2):
 b=zeros(4)
 b[i,j],b[j,i]=1,-1
 basis.append((g[i]*g[j],0,zeros(4,1),b))
n=0
for L,h,u,C in basis:
 for B,k,v,D in basis:
  cd=trace(C.T*D)/2
  assert trace(L*B.H)==4*(h*k+u.dot(v)+cd)
  for i,j in combinations(range(4),2):
   for t in (eye(4)[:,i],eye(4)[:,i]+eye(4)[:,j]):
    # Check the quadratic polynomial in t, polarizing every mixed coefficient.
    X=sum((g[r]*t[r,0] for r in range(4)),zeros(4))
    ans=(h*k-u.dot(v)+cd)*t.dot(t)+2*u.dot(t)*v.dot(t)-2*(C*t).dot(D*t)
    assert (trace(L*X*B.H*X)-4*ans).expand()==0,(L,B,t,trace(L*X*B.H*X),ans)
    n+=1
  X=g[3];assert trace(L*X*B.H*X)==4*(h*k-u.dot(v)+cd+2*u[3]*v[3]-2*C[:,3].dot(D[:,3]))
  T=diag(1,1,1,0)
  spatial=sum(trace(L*g[i]*B.H*g[i]) for i in range(3))
  assert spatial==4*(3*(h*k-u.dot(v)+cd)+2*u.dot(T*v)-2*trace(C.T*D*T))
print("Three spatial current trace independently checked")
