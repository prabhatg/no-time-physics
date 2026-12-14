"""Conserved EdS CMB audit. No random draws."""
from fractions import Fraction as Q
from math import comb,factorial,isqrt
from functools import lru_cache
from collections import defaultdict
from itertools import product
import z3 as z
def proof(label,goal,*where):
 s=z.SolverFor('QF_NRA')
 s.add(*where,z.Not(goal)); status=s.check();print(label,status)
 assert status==z.unsat
u,v,t,h,d,k,r,p=z.Reals('u v t h d k r p')
W3=1-u/10+u*u/280-u**3/15120
W2=1-u/10+u*u/280
sinc=1-u/6+u*u/120-u**3/5040+u**4/362880-u**5/39916800
proof('ball transform positive',W3>Q(34,100),0<=u,u<=9)
proof('monotone surviving profile',4*sinc>Q(41,100)*W2,0<=u,u<=9)
proof('positive Bessel lower',u/15-u*u/210>=0,0<=u,u<=9)
proof('radiation cosine',1-u/2+u*u/24-u**3/720>=-Q(17,100),0<=u,u<=3)
proof('weighted ball',1/z.RealVal(20)-u/420+u*u/20160<=Q(1,10)*W3,0<=u,u<=9)
proof('radiation pressure floor',1-r/3>=Q(63,100),r<=Q(17,100)+9*Q(26,25)/10)
proof('momentum by parts',-(4*u**10)/3+4*u**8*u**2/3==0)
proof('turn on early polynomial',u**8*v**3>=0,u>=0,v>=0)
proof('energy compensation pressure',t-r==-(1+k)*r,t==-k*r)
proof('survival covariance',u*v*(1+h)-u*v==u*v*h)
proof('independent sectors',p*p==k*k*r*r,p==k*r)
def atan(x):
 s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(24))
 return s,s+x**49/49
lo,hi=atan(Q(1,5));a,b=atan(Q(1,239))
pi=(16*lo-4*b,16*hi-4*a)
def report(name,lo,hi=None,S=10**14):
 if hi is None:hi=lo
 assert hi>=lo
 print(name,lo*S//1,-(-hi*S//1),'x1/'+str(S))
def roots(lo,hi):
 assert 0<=lo<=hi
 S=10**30
 return Q(isqrt(lo*S*S//1),S),Q(isqrt(hi*S*S//1)+1,S)
@lru_cache(None)
def beta(i,j):
 return Q(factorial(i)*factorial(j),factorial(i+j+1))
def W(m):
 return Q((-1)**m*6*(m+1),factorial(2*m+3))
def j2(n):
 return Q((-1)**n*4*(n+2)*(n+1),factorial(2*n+5))
assert j2(0)==Q(1,15) and j2(1)==Q(-1,210)
# F = delta^5 G. Bessel expansion in z=K delta. Use x^{-6} binomial series through order P.
def series(speed,P,bessel):
 g=defaultdict(Q)
 for m,n,i,j in product(range(bessel+1),range(bessel+1),range(11),range(P+1)):
  a=4+2*m+i
  c=12*W(m)*speed**(2*m)*j2(n)*comb(10,i)*comb(j+5,5)*beta(a,j+2*n+2)/a
  g[2+2*(m+n),10-i,i+j]+=c
 return g
def burst(g,s,l,h):
 vals=defaultdict(Q)
 for (d,i,j),c in g.items():vals[d]+=c*s**i*(1-s)**j
 return sum(v*w*(h**(d+e+3)-l**(d+e+3))/(d+e+3) for d,v in vals.items() for e,w in vals.items())
for speed in [Q(1),Q(1,2)]:
 P=22
 g=series(speed,P,3)
 for s in [Q(1,4),Q(1,2)]:
  D=1-s
  floor=Q(10,3)*speed**3*D**4*burst(g,s,2*D,4*D)
  for label,press in [('dust',Q(1)),('radiation',Q(63,100))]:
   report('burst floor s='+str(s)+' v='+str(speed)+' '+label,*roots(press**2*floor/pi[1],press**2*floor/pi[0]))
# For variable s, an integral lower bound by Cauchy in s with weight s^8 delta^7.
# Restrict to [1/4,1] in s, replacing s = (1+3t)/4, delta=3(1-t)/4.
@lru_cache(None)
def area(i,j):
 return Q(3,4)**(j+1)*sum(comb(i,w)*3**w*beta(w,j) for w in range(i+1))/4**i
def first(P):
 g=series(Q(1),P,3);tot=defaultdict(Q)
 for (d,i,j),c in g.items():tot[d]+=c*area(8+i,7+j)
 return sum(a*b*3**(3+r+s)/(3+r+s) for r,a in tot.items() for s,b in tot.items())/area(8,7)
I=16*Q(4,3)*pi[1]*beta(8,3)
assert I<Q(34,1000) and 12*I<Q(41,100) and 1/(1-I)<Q(26,25)
report('max I',I)
for P in [8,22]:
 F=Q(640,9)*Q(966,1000)**2*first(P)
 report('lower variance P='+str(P),F)
for label,press,G in [('dust',Q(1),Q(1,17)),('radiation',Q(63,100),Q(1,3)*(Q(4,15)+Q(8,17)*(Q(1,14)+Q(1,15))))]:
 # Warning: dust prefactor is 12/(17*12), from integral t^16.
 report(label+' lower response',*roots(F*press**2,F*press**2))
 report(label+' sufficient response',*roots(I*G*G,I*G*G))
 for b in map(Q,['.69991','.0069991','.0000069991']):
  for N in (1,4096):
   ll=F*press**2*b*b/N
   hh=I*G*G*b*b/N
   report(label+' b='+str(b)+' N='+str(N),*roots(ll,hh))
   report('q necessary ceiling',min(1,Q(1,10**10)/ll))
   report('q sufficient ceiling',min(1,Q(1,10**10)/hh))
for power in [0,6]:
 Gdust=12*Q(1,(11+power)*(6+power))
 Grad=Q(4,6+power)*(Q(4,9+power)+Q(8,11+power)*(Q(1,8+power)+Q(1,9+power)))
 report('generic dust rms gain exponent='+str(power),Gdust)
 report('generic radiation rms gain exponent='+str(power),Grad)
