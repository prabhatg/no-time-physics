"""Independent genus-zero mirror expansion to primitive bidegrees."""
from math import factorial
from fractions import Fraction as F
# Four coefficients of a truncated series x²=y²=0 in Novikov variables.
def add(a,b):return [x+y for x,y in zip(a,b)]
def mul(a,b):
 return [sum(a[i]*b[k-i] for i in range(k+1) if i&k==i) for k in range(4)]
def scale(k,v):return [k*x for x in v]
def inverse(v):
 assert v[0]==1
 t=[0]+v[1:]
 return add(add([1,0,0,0],scale(-1,t)),mul(t,t))
def H(n,d=1):return sum((F(1,i**d) for i in range(1,n+1)),F(0))
I=[];X=[];Y=[];XX=[];XY=[];YY=[]
for a,b in [(0,0),(1,0),(0,1),(1,1)]:
 n=3*a+3*b
 c=F(factorial(n),factorial(a)**3*factorial(b)**3)
 x=3*(H(n)-H(a));y=3*(H(n)-H(b))
 I.append(c);X.append(c*x);Y.append(c*y)
 XX.append(c*(x*x-9*H(n,2)+3*H(a,2))/2)
 YY.append(c*(y*y-9*H(n,2)+3*H(b,2))/2)
 XY.append(c*(x*y-9*H(n,2)))
norm=lambda t:mul(t,inverse(I))
A,B=norm(X),norm(Y)
print('I0',I,'flat corrections',A,B)
xx=add(norm(XX),scale(F(-1,2),mul(A,A)))
yy=add(norm(YY),scale(F(-1,2),mul(B,B)))
xy=add(norm(XY),scale(-1,mul(A,B)))
for name,V in [('x',yy),('y',xx)]:
 J=scale(3,add(xy,V))
 J[3]-=J[1]*A[2]+J[2]*B[1]
 print('divisor',name,*J)
 assert J==([0,189,0,8262] if name=='x' else [0,0,189,8262])
