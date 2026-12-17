from model import *
from fractions import Fraction as F
def test(a,P):
 # A putative channel below E*=2E(P/2) has each single-axis momentum on physical branch.
 T=2*pole((A(0),A(0),A(P)/2),a)
 t=a*T
 assert t < A('.4')
 assert 1+(1-t.sinh()**2).sqrt()>t.cosh()
 assert (t.sinh().asin()*2+t/A(".97"))<2*A.pi()-a*P
 assert 2*(t/2).sinh().asin()<A(".42")
 u=A(".42"); assert 2*(u/2).sin().asinh()/u>A(".97")
 x=a*P/2;s=x.sin();b=1-x.cos();c=(a*T/2).cosh();d=a.tanh()**2
 vel=s*(x.cos()-d*(c-b))/(((1-d)*c+d*b)*(c*c-1).sqrt())
 assert vel<A(".9")
 # Compact physical momenta imply C is increasing with each absolute component at fixed other components
 d=a.tanh()**2
 assert (1-t.sinh()**2).sqrt()>d*t.cosh()
 # Axial E''>0 if C''(C²-1)-CC'^2>0
 count=0;minval=A(2)
 def certify(l,r,depth=0):
  nonlocal count,minval
  p=A(l.numerator)/l.denominator+A(.5,.5)*(r-l).numerator/(r-l).denominator
  x=p*a;y=x.cos();s=x.sin()
  b=1-y;c=(((1-d)*(1+s*s)+d*b*b).sqrt()-d*b)/(1-d)
  h=(1-d)*c+d*b
  cp=s*(y-d*(c-b))/h
  cpp=((2*x).cos()-d*y*(c-b)-d*s*(2*cp-s)-(1-d)*cp*cp)/h
  defect=(cpp*(c*c-1)-c*cp*cp)/(a*a)
  if defect>0:
   count+=1
   minval=min(minval,defect.lower())
   return
  assert depth<=18,(x,a,P)
  certify(l,(l+r)/2,depth+1)
  certify((l+r)/2,r,depth+1)
 certify(F(0),F(P))
 print(P,int(float(a)**(-1)),count,int((minval*10000).floor().unique_fmpz()),int((T*10**9).floor().unique_fmpz()))
for P in (1,2,3):
 for k in ([8,16,32,64,128] if P==2 else [64,128]):
  test(1/A(k),P)
