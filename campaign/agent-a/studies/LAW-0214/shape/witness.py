from more import *
from fractions import Fraction as R
from math import prod

def mid(t):return mp.mpf(t.mid().str(175,radius=False))
def arb(t):return A(t.numerator)/t.denominator

def audit(n,end,o,upper=True):
 print('Uniform error on',n,'nodes, max Z',end,'shift',o)
 Z=[R(end)*(i+R(o))/(n+R(o)) for i in range(1,n+1)]
 z=list(map(arb,Z))
 # Numerical proposal. Actual certificate uses rational arithmetic and intervals.
 _,v=matrix(z)
 w=[sum(t*(-x)**i for i,t in enumerate(v))**2/(x*prod(y-x for y in Z if y!=x)) for x in Z]
 c=v[-1]**2
 # Polynomial identity of degree n. n+1 exact values suffice.
 for t in range(n+1):
  lhs=(c+sum(a*x/(t+x) for x,a in zip(Z,w)))*prod(t+x for x in Z)
  assert lhs==sum(a*t**i for i,a in enumerate(v))**2
 U=[1-1/F(x) for x in z]
 d=-(A(c)+sum(arb(a)*u for a,u in zip(w,U)))/arb(sum(map(abs,w)))
 print('P coefficients in ascending order',*v)
 print('Lower on supremum error',d.str(13))
 assert d>0
 if not upper:return d
 # Candidate positive rival. Freeze its atoms and probabilities as exact rationals.
 roots=mp.polyroots(v[::-1],maxsteps=1000,extraprec=320)
 assert min(roots)>0
 T=[R(mp.nstr(t,60)) for t in roots]
 J=mp.matrix([[mid(x/(arb(t)+x)) for t in T] for x in z])
 q=mp.qr_solve(J,mp.matrix([mid(u)+mp.sign(a)*mid(d) for u,a in zip(U,w)]))[0]
 W=[R(mp.nstr(a,60)) for a in q]
 W[-1]=1-sum(W[:-1])
 assert min(W)>0 and sum(W)==1
 loss=[arb(sum(a*x/(t+x) for t,a in zip(T,W)))-u for x,u in zip(Z,U)]
 cost=max(abs(x).upper() for x in loss)
 print('Rival atoms',*T)
 print('Rival weights',*W)
 print('Rival residuals',*[t.str(12) for t in loss])
 print('Upper on supremum error',cost.str(16))
 assert cost.upper()>=d.lower() and cost<d+A('1e-40')
 return d
if __name__=='__main__':
 w=[363,-2738,5547,-3267]
 def value(U):
  return (98+sum(a*U(A(i+1)) for i,a in enumerate(w)))/sum(map(abs,w))
 a=value(lambda x:1-1/F(x))
 b=value(lambda x:(x/(1+x)+x/(3+x))/2)
 print('Simple four-node normalized residual, order and positive control',a.str(13),b.str(13))
 assert a<A('-.000017317') and b>0
 assert audit(4,4,0)>A('1.73186e-5')
 assert audit(8,1,0)>A('4.96659e-9')
 assert audit(28,'.098',0,False)>A('1.17e-26')
 for n,end in [(4,4),(8,1),(28,'.098')]:audit(n,end,'.5',False)
