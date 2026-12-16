import sys
sys.path.insert(0,'../static')
from work import *
from fractions import Fraction as F
ctx.prec=260
def up(x):return int(x.upper().ceil().unique_fmpz())
def test(k,eta,mass,t,c,B):
 a=A(1)/2**k
 h=A(eta.numerator)/eta.denominator
 m=A(mass.numerator)/mass.denominator
 v=6+2/h**2+(m*a)**2
 d=c/(2*h*a**2)
 # off-axis relative to straight term at 2T
 y=(v/(m*a)**2).log()+2*t/(h*a)*((v*h*h).log()+B*h*g/2)-2*d/3
 assert y> -32 or y< -32
 return y
print('kind,eta,m,T,first,logUpperAtFirst,p1overlap,p2overlap')
for mode,c,B in [('atom',C,q),('vertex',C,b),('Maxwell',0,A(1)/8)]:
 for eta in [1,F(1,2),2]:
  for m in [1,F(1,2),2]:
   for t in [1,4,16,64]:
    vals=[test(k,eta,m,t,c,B) for k in range(8,81)]
    passes=[i+8 for i,x in enumerate(vals) if x< -32]
    if not passes:
     assert mode=="Maxwell"
     print(mode,eta,m,t,'none','','','',sep=',')
     continue
    k=passes[0]
    assert passes==list(range(k,81))
    assert -(1-2*(-A(32)).exp()).log()<A('3e-14')
    # under a 99% lower gap test the fraction at the lowest pole at T is tiny
    z=A(m.numerator)/m.denominator
    overlap=[(-A('.99')*((z*z+p*p).sqrt()-z)*t)/(1) for p in [1,2]]
    print(mode,eta,m,t,k,up(vals[k-8]),*(up(v.exp()*10**12/(1-2*(-A(32)).exp())) for v in overlap),sep=',')
# Rising-duration follow-up. Preserve misses on the original k grid.
for eta in [1,F(1,2),2]:
 for m in [1,F(1,2),2]:
  for k in [64,68,72,76,80]:
   t=2**(k//2)
   y=test(k,eta,m,t,C,b)
   print('growth',eta,m,k,int(y< -32),up(y),'','',sep=',')
   if k>=72: assert y< -32
