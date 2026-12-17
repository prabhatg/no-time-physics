from sympy import symbols,diag,Matrix,expand,eye
from fractions import Fraction as F
from panel import P,params
a,b,s,t,u,v,g=symbols('a b s t u v g', positive=True)
S=Matrix([[s,t],[u,v]])
H=diag(a,b)
assert expand((S.T*H*S).det()-a*b*(s*v-t*u)**2)==0
G=diag(g,1/g)
assert G.T*H*G==diag(a*g*g,b/g**2)
assert expand(((G.T*H*G).trace()-H.trace())*g**2-(g**2-1)*(a*g**2-b))==0
print('exact determinant and trace checks')
for a,b in ((F(1,3000),F(1,3750)),(F(5),F(4))):
 print('sum of both excited gaps before,after,difference',a+b,a*6/5+b*5/6,a*6/5+b*5/6-a-b)
m=params[1][0]
p=F(m,P)**3
q=F((m*m+1)//2,P**2)
n=1
while max(4*p*(1-p),4*q*(1-q))>F(1,20)*n*(q-p)**2:n+=1
print('Chebyshev sufficient independent triples for 5 percent error each',n)
