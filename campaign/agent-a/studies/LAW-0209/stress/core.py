from fractions import Fraction as F
from math import factorial
import sympy as S
x=S.Symbol('x')
def poly(p):
 return [F(q) for q in reversed(S.Poly(S.expand(p),x).all_coeffs())]
def moment(p,j=0):
 return sum(v/F(i+1+2*j) for i,v in enumerate(p))
def tick(v):
 y=int(v*10**12)
 assert abs(v*10**12-y)<1
 return y
def radial(a,sign):
 f=1+a*(1-x*x)/2
 p=poly(x*x*f*(1-x*x)**2)
 c=moment(p,1)/moment(p)
 assert 0<c<1
 U=x*(f+sign*(1-x*x)**2*(x*x-c))
 D=lambda y:S.diff(y,x)
 assert U.subs(x,1)==1 and D(U).subs(x,1)==1-a
 norm=moment(poly(U*U))
 ext=1/(2*a)+2/(2*a)**2+2/(2*a)**3
 I=norm+ext
 A=poly((D(U)-U/x)**2)
 C=poly(U*D(D(U)))
 W=poly(x*(U*D(D(D(U)))-D(U)*D(D(U))))
 jump=a*a-2*a-F(D(D(U)).subs(x,1))
 # Contributions in units of B
 scale=1/(a*a*I)
 kin=(moment(A)+a*a*ext)*scale
 core=(moment(C)-a*a*norm)*scale
 tail=-2*a*(1/(2*a)+1/(2*a)**2)*scale
 force=-moment(W)*scale
 edge=-jump*scale
 assert kin+core+tail==-1
 assert 2*kin+force+tail+edge==0
 assert abs(edge)>0
 print('radial',int(1/a),sign,*map(tick,[c,norm,norm/I,kin,core,tail,force,edge]))
 return norm,I,A,C,W,jump
def compare(a):
 p=radial(a,1);m=radial(a,-1)
 assert p[:2]==m[:2]
 scale=1/(a*a*p[1])
 diffs=[[i-j for i,j in zip(u,v)] for u,v in zip(p[2:5],m[2:5])]
 jump=p[5]-m[5]
 n=20
 terms=[]
 for j in range(n):
  A,C,w=[moment(p,j) for p in diffs]
  F0=w+jump
  d=2*j+1
  zz=2*A/(d+2)-(A+C)/d-F0/(d*(d+2))
  assert zz==0
  tr=-(A+3*C)/d-F0/(d*d)
  terms.append(scale*tr/2)
 assert terms[0]==0
 # Integral of absolute radial weights bounded by sum of absolute coefficients.
 B=scale*(sum(sum(abs(v) for v in p) for p in diffs)*3+abs(jump))
 for z in [F(0),a,F(1),F(2)]:
  err=B*z**(2*n)/factorial(2*n)
  assert err<F(1,10**20)
  t=sum((-1)**i*z**(2*i)/factorial(2*i)*v for i,v in enumerate(terms))
  if z:assert abs(t)>err
  assert abs(t)+err<F(1,100) or abs(t)-err>F(1,100)
  print('wave',int(1/a),z,tick(t),int(abs(t)>F(1,100)))
if __name__=="__main__":
 print('units 1e−12 absolute error <2 ticks')
 print('radial 1/a sign c innerNorm innerProb T Vin Vout smoothForceStress boundaryStress')
 print('wave 1/a kR transversePlusMinusOverB above1pct')
 for i in (2,8,32,128,512):
  compare(F(1,i))
