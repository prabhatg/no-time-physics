from scan import *
import magnetic
from math import factorial
from flint import ctx
ctx.prec=640
# LAW-0213/species/bounds.py with identical input intervals
l=A('.12628076171');r=A('.12628076172')
a=A('1.90506925657');b=A('1.90506925659')
def rapid(x,y):return magnetic.balance(18,x,y)[1][-1][-1][3]
H=rapid(l,a).union(rapid(r,b))
def heavy(U,G):
 out=[]
 for count,x in [(52,G),(18,H)]:
  beta=x.lower().tanh().union(x.upper().tanh())
  out.append((U*(1-beta*beta),U,beta,x,A(count)/6,A(0)))
 return out
def total(U):
 return vis(U)[3]+heavy(U,a.union(b))
def shear(U):
 return sum(u*parts(v,x,j,d)[0] for _,u,v,x,j,d in total(U))-L
assert shear(l)<0<shear(r)
rows=total(l.union(r))
rho=P/2+sum(u*u*parts(y,x,j,d)[1] for _,u,y,x,j,d in rows)
