"""Exact toric I-function through degree (2,1), primitive coefficient."""
from fractions import Fraction as F
from math import factorial
from itertools import product
D=list(product(range(3),range(2)))
def plus(*args):return {d:sum(u[d] for u in args) for d in D}
def mul(x,y):return {(i,j):sum(x[a,b]*y[i-a,j-b] for a in range(i+1) for b in range(j+1)) for i,j in D}
def scl(k,X):return {d:k*t for d,t in X.items()}
def exp(x):
 r=unit
 for k in [3,2,1]:r=plus(unit,scl(F(1,k),mul(x,r)))
 return r
def H(n,d=1):return sum((F(1,i**d) for i in range(1,n+1)),F(0))
unit={d:int(d==(0,0)) for d in D}
I,X,Y,XX,XY,YY=[{} for _ in range(6)]
for a,b in D:
 n=3*a+3*b
 c=F(factorial(n),factorial(a)**3*factorial(b)**3)
 x=3*(H(n)-H(a));y=3*(H(n)-H(b))
 I[a,b]=c;X[a,b]=c*x;Y[a,b]=c*y
 XX[a,b]=c*(x*x-9*H(n,2)+3*H(a,2))/2
 YY[a,b]=c*(y*y-9*H(n,2)+3*H(b,2))/2
 XY[a,b]=c*(x*y-9*H(n,2))
inv=unit
for _ in range(3):inv=plus(unit,mul(inv,plus(unit,scl(-1,I))))
assert mul(inv,I)==unit
A,B=mul(X,inv),mul(Y,inv)
R=plus(mul(XY,inv),scl(-1,mul(A,B)))
for name,V,C in [('x',YY,B),('y',XX,A)]:
 S=scl(3,plus(R,mul(V,inv),scl(F(-1,2),mul(C,C))))
 terms={}
 for i,j in D:
  terms[i,j]=u=S[i,j]
  corr=exp(plus(scl(i,A),scl(j,B)))
  S={d:v-(u*corr[d[0]-i,d[1]-j] if d[0]>=i and d[1]>=j else 0) for d,v in S.items()}
 print(name,terms)
 assert not any(S.values())
 assert terms[1,1]==8262 and terms[1,0]+terms[0,1]==189
 if name=='x':value=terms[2,1]/2
 else:assert terms[2,1]==value
print('mixed (2,1)',value,'divided by nine',value/9)
