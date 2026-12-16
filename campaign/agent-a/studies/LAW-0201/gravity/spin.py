"""Independent Clifford trace from the individual vertices, polynomial arithmetic."""
from sympy import symbols, Matrix, eye, zeros, I, diag, expand, rem
E,k,m,t=symbols('E k m t')
s=4*E**2
def check(y):
 assert expand(rem(expand(y),m**2-E**2+k**2,m))==0
sigma=[Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1)]
gamma=[diag(1,1,-1,-1)]+[zeros(2).row_join(x).col_join((-x).row_join(zeros(2))) for x in sigma]
g=diag(1,-1,-1,-1)
for i in range(4):
 for j in range(4):
  assert gamma[i]*gamma[j]+gamma[j]*gamma[i]==2*g[i,j]*eye(4)
p=Matrix([E,0,0,k]);q=Matrix([E,0,0,-k]);P=p+q
F=p-q
scalar= -p*q.T-q*p.T+g*((p.T*g*q)[0]+m*m)+2*t*(P*P.T-g*s)
dirac=[[ (gamma[i]*F[j]+gamma[j]*F[i])/4 for j in range(4)] for i in range(4)]
u=gamma[0]*E-gamma[3]*k+m*eye(4)
v=gamma[0]*E+gamma[3]*k-m*eye(4)
def norm(a):return (u*a*v*a).trace()
for i in range(4):
 check(scalar[0,i])
 check(norm(dirac[0][i]))
for z in u*(gamma[0]*E-gamma[3]*k-m*eye(4)):check(z)
for z in v*(gamma[0]*E+gamma[3]*k+m*eye(4)):check(z)
ts=(scalar*g).trace()
tf=sum([dirac[i][i]*g[i,i] for i in range(4)],zeros(4))
check(ts-s*(1-6*t)-2*m*m)
check(norm(tf)-2*m*m*(s-4*m*m))
for z in u*(tf-m*eye(4))*v:check(z)
# Average traceless norm over the five tensor states.
ttScalar=(sum(scalar[i,j]**2 for i in range(1,4) for j in range(1,4))-ts**2/3)/5
ttSpin=(sum(norm(dirac[i][j]) for i in range(1,4) for j in range(1,4))-norm(tf)/3)/5
check(ttScalar-8*k**4/15)
check(ttSpin-2*s*k**2/3+16*k**4/15)
check(2*ttScalar+ttSpin-s*(s-4*m*m)/6)
a=2*(1-6*t)
check(4*(2*ts**2+norm(tf))-2*(s**2*(a+1)**2-(2*a+1)*s*(s-4*m*m)))
check(2*ts-(a+1)*s+(s-4*m*m))
print('16 Clifford products, free Ward projections, two traces and TT average verified')
