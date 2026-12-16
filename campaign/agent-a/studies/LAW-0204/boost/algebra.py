from z3 import *
from sympy import symbols, diff, factor, Rational as R, gamma, sqrt, pi, simplify
def reject(name,*constraints):
 s=SolverFor('QF_NRA')
 s.add(*constraints)
 r=s.check()
 print(name,r)
 assert r==unsat
q,t,a,b,r,f,v,w,j,k=Reals('q t a b r f v w j k')
reject('positive increment',q>0,t>=0,a>=0,a*q/(q+t)<0)
reject('UV pole',q>0,t>=0,a>=0,r>0,b<r,b==r+a*q/(q+t))
reject('two costs',a!=b,r!=0,r+a*j==0,r+b*j==0)
reject('instant matching',v>0,w>0,k>0,
       j/k-t*(1/v+1/w)/2+(f-1)*(j/k-t*(1/v+1/w)/2)!=f*(j/k-t*(1/v+1/w)/2))
# absolute integrated tail majorant ratio B_{j+2}/B_j
reject('tail',j>=80,5000>=(j+1)**3)
x=symbols('x')
p=1-9*x+8*x*(x+1)-R(4,3)*x*(x+1)*(x+2)
print(factor(p))
c=pi/24
for j in [-1,0,1]:
 a=R(j+2,2)
 assert p.subs(x,a)==0
 if j>=0:
  z=simplify((4/sqrt(6))*4*pi/(2**(2*j+1)*(j+1))*gamma(a)/(4*c**a)*diff(p,x).subs(x,a)/4)
  print('coefficient',j,z)
  assert simplify(z-(4/sqrt(6) if j==0 else -1))==0
from sympy import exp
p=1-9*x**2+8*x**4-R(4,3)*x**6
assert simplify(diff(x**3*exp(-x**2),x,3)/6-exp(-x**2)*p)==0
print('BD three integrations by parts')
a,j=Reals('a j')
reject('convex chord',a>0,q>=0,q<=1,r==q*t+(1-q)*j,
       a*r*r+b*r>q*(a*t*t+b*t)+(1-q)*(a*j*j+b*j))
reject('negative polynomial',a<0,b<0,t<0,q>=0,a+b*q+t*q*q>=0)
