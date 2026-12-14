"""Reviewer's exact optimum with independent conditional comparator noise."""
import sympy as s
from math import comb
from shells import table
t=s.sqrt(5)
v=(1+t)/4
u=(1+v)/2
x=s.Symbol('x')
T=s.Matrix(5,5,lambda k,j:s.expand((1-u+u*x)**j*(u+(1-u)*x)**(4-j)).coeff(x,k))
w=(10*t-18)/11
r=s.Matrix([4,3,1-w,w,2])
assert w>0 and w<1
c=[(999+380*t)/352,-(15+13*t)/16,(46+27*t)/176]
M=s.Matrix([[comb(j,i)*(2 if i==2 else 1) for j in range(5)] for i in range(3)])
slack=(M.T*s.Matrix(c)-T.T*r).applyfunc(s.simplify)
assert all(s.simplify(a-b)==0 for a,b in zip(slack,[(15+10*t)/22,0,0,0,0]))
p=s.Rational(17,25)
L=M.col_join(s.Matrix([[1,0,0,0,0]])).col_join(T[2,:]-T[3,:])
q=(L.inv(method='DM')*s.Matrix([1,4*p,12*p*p,0,0])).applyfunc(s.simplify)
b=(T*q).applyfunc(s.simplify)
assert all(y>=0 for y in q) and b[2]==b[3]>b[4]>b[1]>b[0]>0
gain=s.simplify(4*v*(2*p-1)-r.dot(b))
assert s.simplify(gain-(140628*t-303231)/220000)==0
print('exact dual slack',list(slack),'gain',gain,float(gain))
table('kernel',[dict(k=k,input=q[k],inputDecimal=float(q[k]),output=b[k],outputDecimal=float(b[k]),
  cost=r[k],slack=slack[k]) for k in range(5)])
