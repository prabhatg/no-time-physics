from sympy import *
from itertools import product
d=symbols('a b c')
def gram(i,j):
 if i<0 or j<0:return int(i==j)
 return 1 if i==j else 1-d[3-i-j]
def dot(v,w):
 return expand(sum(a*b*gram(i,j) for i,a in v for j,b in w))
P2=R2=PR=0
for h in product([0,1],repeat=3):
 P=[];R=[]
 for i in range(3):
  j=(i+1)%3;k=(i+2)%3
  if h[j]==h[k]:P.append((i if h[i] else -1,d[i]*(1-2*h[j])))
  else:R.append((-1 if h[i] else i,d[i]*(2*h[i]-1)))
 P2+=dot(P,P);R2+=dot(R,R);PR+=dot(P,R)
print(P2,R2,PR,simplify((P2+R2+2*PR)/4))
assert expand(P2+PR)==expand(R2+PR)==4*sum(t*t for t in d)
u,v,s=symbols('u v s',positive=True)
x=u*s;y=v*s
f=x/tan(x)*y/tanh(y)
g=x/sin(x)*y/sinh(y)
assert integrate(s*exp(-s),(s,0,oo))==1
results=[]
for name,fn in [('Dirac',-2*f),('complex_scalar',g)]:
 L=fn.series(s,0,5).removeO().expand().coeff(s,4)
 c=L.coeff(u,4)
 r=L.coeff(u,2).coeff(v,2)+2*c
 assert expand(L-c*(u*u-v*v)**2-r*u*u*v*v)==0
 results.append(c+r/4)
 print(name,'c d combined',c,r,c+r/4)
assert results==[Rational(11,90),Rational(1,45)]
assert cancel((1-u)*u**2/(1+u)-(-u**2+2*u-2+2/(1+u)))==0
j=6*(-Rational(1,9)+Rational(2,4)-2+pi**2/6)
assert j==pi**2-Rational(29,3)
print('weighted moment',j)
# Independent numerical triangle integration
from scipy.integrate import dblquad
def w(z,t):
 a,b,c=t,z,2-z-t
 return ((1-a)/(b*c))**2+((1-b)/(a*c))**2+((1-c)/(a*b))**2
for n,target in enumerate([pi**2-9,j]):
 a,err=dblquad(lambda z,t:w(z,t)*(z*t*(2-z-t))**n,0,1,lambda t:1-t,lambda t:1,
               epsabs=2e-11,epsrel=2e-11)
 assert abs(a-float(target))<1e-10
 print('triangle',n,round(a,10))
