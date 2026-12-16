import sympy as S
from z3 import *
n,p,r,a,s,t,u,v,q,k=S.symbols("n p r a s t u v q k")
def exact(z):assert S.cancel(z)==0
d=lambda r:(n+4)*r-n
h=lambda r:4*r/d(r)
exact((1/(t-n)-1/(t-s))/(n-s)-1/((t-n)*(t-s)))
exact(h((t)/(t+4))-t/(t-n))
exact(h(r)-h(p)+4*n*(r-p)/d(p)**2-4*n*(n+4)*(r-p)**2/(d(r)*d(p)**2))
exact(((1-r)*h(a)+(r-a))/(1-a)-h(r)-n*(n+4)*(r-a)*(1-r)/(d(a)*d(r)))
# Scalar stress vertex divided difference including trace term.
V=(u-v)/(s-t);H=(s*v-t*u)/(s-t)
exact(s*V+H-u);exact(t*V+H-v)
# q=p-r, p²=s, r²=t, p.r=k. T=V[p r+r p−δ(p.r)]−δH.
exact((s-k)*V+k*V+H-u)
exact((k-t)*V-k*V-H+v)
# Correct arbitrary piece transverse to q: uμ= q²(p+r)μ−(s−t)qμ.
exact((s+t-2*k)*(s-t)-(s-t)*(s+t-2*k))
print("exact secant, tangent, endpoint chord and scalar Ward identities")
def prove(name,*cs):
 z=SolverFor('QF_NRA'); z.add(*cs)
 status=z.check();print(name,status)
 assert status==unsat
n,r,t,d,w,u,x=Reals('n r t d w u x')
prove("support",t>=20,r*(t+4)==t,Or(6*r<5,r>=1))
prove("positive denominator",n>0,n<4,6*r>=5,(n+4)*r<=n)
prove("tangent sign",n>0,n<4,r>=0,4*n*(n+4)*(x-r)**2<0)
prove("chord sign",n>0,n<4,6*r>=5,r<=1,n*(n+4)*(6*r-5)*(1-r)<0)
prove("one node",t>=20,n>0,n<4,(20-n)*t>20*(t-n))
prove("width",d>0,w>0,u>=0,w*d>w*(d+u))
prove("threshold alternatives",0<d,d<u,d+u==2*x,Or(x<=d,x>=u))
prove("triangle",0<=x,x<=1,1-x*(1-x)-RealVal("1.99")**2*x**2/4<=0)
