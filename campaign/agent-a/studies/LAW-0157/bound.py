"""Scale-invariant lower bound in one explicitly chosen orthonormal basis."""
from residue import *
def norm2(c):
 x,y=c
 return x*x-x*y+y*y
def frob2(X):return sum(norm2(c) for r in X for c in r)
def lower(X):
 a,b=X[0][:2]; c,d=X[1][:2]
 return norm2(det(a,b,c,d))/frob2([[a,b],[c,d]])
M,N=compute()
ratio2=lower(M)*lower(N)/frob2(form(M,N))**2
print('squared coefficient',ratio2)
print('coefficient %.8g'%float(ratio2)**0.5)
print('illustrative min relative projection %.8g'%(float(ratio2)**0.5*0.0411/2))
