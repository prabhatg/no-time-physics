"""Boundary 17-1 in the archived 0111 splitting. Characteristic zero."""
import sympy as s

X=s.symbols('x0:26')
w=s.symbols('X0 X1 Y0 Y1 b01 b10 b22 b33')
x,y,v=X[16],X[24],X[18]
def tensor(path,scale):
    m=s.zeros(26,1)
    for line in open(path):
        i,*js,c=line.split()
        m[int(i)]+=s.Rational(c)/scale*s.prod(X[int(j)] for j in js)
    return m
def fac(Y):return Y.applyfunc(s.factor)
def zero(Y):assert not any(fac(Y))
def show(label,Y):print(label,[(i,s.factor(u)) for i,u in enumerate(Y) if s.cancel(u)])

# The affine span with coordinate 20 still free is also used by normal and quartic.
a=s.zeros(26,1)
for i in (0,6,8,11,12,14,16,18,20,24):a[i]=X[i]
a[10]=-X[8];a[9]=-X[11];a[21]=3*y
p=tensor('cubic0111.csv',1)
zero(p.xreplace(dict(zip(X,a))))
a[20]=4*x*v/(3*y)
phi=dict(zip(X,a))
def restrict(Y):return fac(Y.xreplace(phi))
J=restrict(p.jacobian(X))
assert J==J.T
Piv=[1,3,5,7,9,13,15,19,22,23,25]
I=s.eye(26)[:,Piv]
D=J.extract(Piv,Piv)
assert s.factor(D.det(method="domain-ge"))==-44000*x**10*y**12
L=I*D.inv(method="DM")*I.T
free=[n for n in range(26) if n not in Piv]
K=fac((s.eye(26)-L*J)[:,free])
zero(J*K)
assert K[free,:]==s.eye(15)
print('free coordinates',free)

from functools import lru_cache
S,B,N,H=s.symbols('S B N H')
W=X[11]
flat=s.symbols('f0:9')
active=[S,B,N,H]
params=active+list(flat)
def ex(p):return p.applyfunc(s.expand)
F=tensor('full.dat',12**4)
h=s.Matrix([flat[0],(S+B)/2,(S-B)/2,flat[1],flat[2]+W*S/(6*y)+(9*W*X[14]**2*y-80*x*x*v*v)/(54*y*y),-flat[2],flat[3],flat[4],flat[5],flat[6],H,flat[7],N,3*flat[8],flat[8]])
b=ex(L*restrict(F)+K*h)
D=b.jacobian(params)
zero(J*b-restrict(F))
def coord(u):
 t=u.copy()
 t[9]+=u[11];t[10]+=u[8];t[21]-=3*u[24]
 return t
def coeff(n,j,*lst):
 path={3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat')
 vec=[a,*lst]
 if n>=5:vec=list(map(coord,vec))
 @lru_cache(None)
 def entry(m,t):
  if not m:return int(t==0)
  return sum(vec[l][m[0]]*entry(m[1:],t-l) for l in range(min(t+1,len(vec))) if vec[l][m[0]])
 t=s.zeros(26,1)
 for row in open(path):
  i,*m,c=row.split()
  value=entry(tuple(map(int,m)),j-n)
  if value:t[int(i)]+=s.Rational(c)/(1 if n==3 else 12**n)*value
 return ex(t)
def residual(j,*lst):
 return ex(sum((coeff(n,j,*lst) for n in range(4,j+1)),s.zeros(26,1))-coeff(3,j,*lst))
zero(coeff(5,5)-restrict(tensor('fifth.dat',12**5)))
Q=residual(5,b)
zero(K.T*Q)
c=ex(L*Q)
zero(J*c-Q)
db=ex(restrict(F.jacobian(X))-s.Matrix.vstack(*(b.T*restrict(s.hessian(f,X)) for f in p)))
P=ex(K.T*db*K)
zero(D.T*db*K)
assert P[4,13]==P[13,4]==2*x*x*y and not P[4,4] and not P[13,13]
assert P==P.T and D[free,:].rank()==13
if __name__=='__main__':show('b',b);show('c',c);show('shift',a.T*db)
