# Exact angular samples independent of numerical matrix evaluation.
import sympy as S
from sympy import Matrix, eye, I, sqrt, zeros, Rational as R
eta=[1,-1,-1,-1]
g=[S.diag(*[1,1,-1,-1])]
for a in [Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),S.diag(1,-1)]:
 g.append(zeros(2).row_join(a).col_join((-a).row_join(zeros(2))))
g5=I*g[0]*g[1]*g[2]*g[3]
def slash(v):return sum((m*x*y for m,x,y in zip(g,v,eta)),zeros(4))
def dot(u,v):return sum(x*y*z for x,y,z in zip(eta,u,v))
for m in [R(1,4),R(1,2),R(1)]:
 for s,v in [(16,6),(20,5)]:
  for c in [R(-1),R(-2,5),R(0),R(7,10),R(1)]:
   a=sqrt(v)/2;b=sqrt(a**2-1)
   p=[a,b*sqrt(1-c*c),0,b*c]
   q=[a,-p[1],0,-p[3]]
   w=(s-v-m*m)/(4*a)
   k=[w,0,0,sqrt(w*w-m*m)]
   A=m*m+2*dot(p,k);B=m*m+2*dot(q,k)
   # Sum with the covariant metric. Ward removes k_mu k_nu/m².
   P=slash(p)+eye(4);Q=slash(q)-eye(4);K=slash(k)
   T=0
   for i in range(4):
    X=(((2*p[i]*eye(4)+g[i]*K)*B-(2*q[i]*eye(4)+K*g[i])*A)*g5).applyfunc(S.expand)
    T-=eta[i]*(P*X*Q*g[0]*X.H*g[0]).trace()
   T=S.expand(T)/S.expand(A*B)**2
   x,y,w=dot(p,k),dot(q,k),dot(p,q)
   V=[S.expand(2*a*B-2*(b+d)*A) for a,b,d in zip(p,q,k)]
   r=S.expand(A+B)
   expr=-4*(dot(V,V)*(w+1)+2*r*(dot(V,p)*y-x*dot(V,q)+dot(V,k)*(w+1))+r*r*(-4*x*y+2*m*m*w+4*m*m))
   assert T==S.expand(expr)/S.expand(A*B)**2 and T>0
   print(m,s,v,c,T,flush=True)
