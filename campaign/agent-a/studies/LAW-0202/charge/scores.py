import sys
sys.path.insert(0,'../static')
from work import *
from fractions import Fraction as F
# constants recalculated above at 155 bits; higher precision for elementary bounds
ctx.prec=240
def floor(x):return int(x.lower().floor().unique_fmpz())
def ceil(x):return -floor(-x)
def report(x):return floor(x*10**9)
def pvalue(x):return A(x.numerator)/x.denominator
def line(*xs):print(*xs,sep=',')
print('kind,eta,m,k,freeLo,freeHi,extraLo,minimumLo,straightHi,dE1freeLo,dE2freeLo')
for eta in [1,F(1,2),2]:
 h=pvalue(eta)
 for mass in [1,F(1,2),2]:
  m=pvalue(mass)
  for k in [8,10,12,13,14,16,20,24,32,40,60,80]:
   a=A(1)/2**k
   v=6+2/h**2+(m*a)**2
   y=2*(h*a*m/2).asinh()
   bare=y/(a*h)
   dp=[2*(h*((m*a)**2+4*(a*P/2).sin()**2).sqrt()/2).asinh()/(a*h)-bare for P in [1,2]]
   for name,soft,c,B in [('Maxwell',A(1)/8,0,A(1)/8),('atom',q,C,q),('vertex',q,C,b)]:
    d=(soft/(12+4/h**2)+c/a**2)/(2*h)
    # prevent an enormous negative argument in exp
    loss=1-(-d.min(A(120))).exp()
    pen=-(1-12*loss/v**2).log()/(4*h*a)
    upper=(v*h*h).log()/(a*h)+(B-soft)*g/(2*a)
    assert pen>0 and bare+pen<upper
    line(name,eta,mass,k,report(bare),ceil(bare*10**9),report(pen),report(pen+bare),ceil(upper*10**9),*map(report,dp))
