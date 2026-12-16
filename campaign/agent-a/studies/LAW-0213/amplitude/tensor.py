import sympy as S
from sympy.physics.matrices import mgamma
import z3
from flint import arb as A,ctx
ctx.prec=144
eta=S.diag(1,-1,-1,-1)
gam=list(map(mgamma,range(4)))
def dot(a,b):return (a.T*eta*b)[0]
def sl(a):return sum([gam[i]*eta[i,i]*a[i] for i in range(4)],S.zeros(4))
def tensors(p,k):
 D=dot(k,k)+2*dot(p,k)
 U=S.eye(4)+sl(p);V=U+sl(k)
 G=S.Matrix(4,4,lambda i,j:S.trace(U*gam[i]*V*gam[j])/2)
 H=(2*p+k)*(2*p+k).T-eta*D
 for t in (G,H):assert (t*eta*k-2*D*p).applyfunc(S.expand)==S.zeros(4,1)
 return G,H
p=S.Matrix([1,0,0,0]);k=S.Matrix([S.Rational(2,3),3,1,-2])
for w in (0,S.Rational(1,2),S.Rational(4,5),S.Rational(3,2),2):
 q=S.Matrix([w,S.sqrt(w*w-1),0,0])
 for sign in [1,-1]:
  a=tensors(p,k);b=tensors(sign*q,k)
  x=dot(p,k);y=dot(q,k)*sign;z=dot(k,k);c=w*sign
  d=16*c*c+(16*c-8)*(x+y)+8*c*z+8*x*y
  s=d+4*(x*x+y*y)-8*z+6*(x+y)*z+3*z*z
  for M,N,f in zip(a,b,(d,s)):
   assert S.expand(S.trace(M*eta*N*eta)-f)==0
print('Ten exact Dirac traces and scalar checks, each Ward contraction gives 2Dp')
x,y,a,b,h,z=S.symbols('x y a b h z')
D=16*h*h+(16*h-8)*(x+y)+8*h*z+8*x*y
T=D+4*(x*x+y*y)-8*z+6*(x+y)*z+3*z*z
for f,goal in [(D,2*a*b+(4-8*h+2*z)*(a+b)+16*h*h-8*h*z+2*z*z+8*z),(T-D,a*a+b*b-z*(a+b)-z*z-8*z)]:
 assert S.expand(f.subs({x:(-z-a)/2,y:(-z-b)/2})-goal)==0
print('Exact radial numerator identities')
z,t,h=z3.Reals('z t h')
for label,e in [('spin',2*((2*h)**2+(2*h-z)**2-4*z)!=(16*h*h-8*h*z+2*z*z-8*z)),('scalar',(4*h-z)**2!=(16*h*h-8*h*z+z*z))]:
 sol=z3.Solver()
 sol.add(e)
 assert sol.check()==z3.unsat
 print('optical numerator',label,'unsat')
alpha=1/A('137.036')
M=2-alpha**2/4
for p in range(4):
 E=(M*M+p*p).sqrt()
 d=(4+p*p+A(0)).sqrt()-E
 err=(2-M)/d-1
 print('P, energy, gap, relative frozen error',p,E.str(16),d.str(13),err.str(9))
 if p: assert err>A('.01')
