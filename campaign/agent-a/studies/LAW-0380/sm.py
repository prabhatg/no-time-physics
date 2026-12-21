"""Top-dominant 2-loop SM MSbar, GUT-normalized U(1). Natural log mu.
Buttazzo et al. 1307.3536 Eqs 55,57-60 and Appendix B.
The two-loop ODE is numerical. Compare independently with the paper's Eq 61.
"""
from math import pi,sqrt,log
from itertools import product
from scipy.integrate import solve_ivp
from scipy.optimize import root,brentq
import numpy as np
loop=1/(16*pi*pi)
MP=1.22089e19
def weak(t,h,z):
 d=t-173.34
 s=(z-.1184)/.0007
 return [sqrt(5/3)*(.35830+.00011*d),.64779+.00004*d,
         1.1666+.00314*s-.00046*d,.93690+.00556*d-.00042*s,
         .12604+.00206*(h-125.15)-.00004*d]
def flow(l,X):
 g,w,s,y,H=X
 a,b,c,u=g*g,w*w,s*s,y*y
 L=loop
 bg=g*a*L*(41/10+L*(199*a/50+27*b/10+44*c/5-17*u/10))
 bw=w*b*L*(-19/6+L*(9*a/10+35*b/6+12*c-3*u/2))
 bs=s*c*L*(-7+L*(11*a/10+9*b/2-26*c-2*u))
 by=y*L*(4.5*u-8*c-9*b/4-17*a/20+L*(
   u*(-12*u-12*H+36*c+225*b/16+393*a/80)+6*H**2-108*c*c-23*b*b/4+
   1187*a*a/600+9*c*b+19*c*a/15-9*b*a/20))
 bh=2*L*(H*(12*H+6*u-9*b/2-9*a/10)-3*u*u+9*b*b/16+27*a*a/400+9*b*a/40+
  L*(H**2*(-156*H-72*u+54*b+54*a/5)+H*u*(-3*u/2+40*c+45*b/4+17*a/4)+
    H*(-73*b*b/16+1887*a*a/400+117*b*a/40)+u*u*(15*u-16*c-4*a/5)+
    u*(-9*b*b/8-171*a*a/200+63*b*a/20)+305*b**3/32-3411*a**3/4000-
    289*b*b*a/160-1677*b*a*a/800))
 return np.array([bg,bw,bs,by,bh])
def integrate(X,span,method='DOP853'):
 sol=solve_ivp(flow,[0,span],X,method=method,rtol=1e-11,atol=1e-13)
 assert sol.success
 return sol.y[:,-1]
def run(t,h,z):
 return integrate(weak(t,h,z),log(MP/t))
def fit(t,h,z):
 d=t-173.34
 a=(z-.1184)/.0007
 return np.array([.6154+.0003*d,.5055,.4873+.0002*a,.3825+.0051*d-.0021*a,
   -.0143-.0066*d+.0018*a+.0029*(h-125.15)])
def fmt(*args): print(*[('%.8f'%i if isinstance(i,float) else i) for i in args])
def scores(fn,t,h,z):
 X=fn(t,h,z)
 return [X[4],flow(0,X)[4]*100]
def both(fn,z):
 sol=root(lambda v:scores(fn,*v,z),[171,125],tol=1e-10)
 assert sol.success and max(abs(sol.fun))<1e-9
 return sol.x
if __name__=='__main__':
 for fn in [run,fit]:
  fmt('method',fn.__name__,'Mt Mh alphaZ -> g1 g2 g3 yt lambda beta')
  for t,h,z in [(173.34,125.15,.1184),(172.1,125.13,.118)]:
   X=fn(t,h,z)
   fmt(t,h,z,*X,flow(0,X)[4])
  for m in [1,2]:
   corners=list(product([172.1-.6*m,172.1+.6*m],[125.13-.11*m,125.13+.11*m],[.118-.0009*m,.118+.0009*m]))
   vals=[fn(*d)[4] for d in corners]
   fmt('lambda at corners',m,min(vals),max(vals))
  for z in [.1162,.1171,.118,.1189,.1198]:
   for t in [171.5,172.1,172.7]:
    h=brentq(lambda h:fn(t,h,z)[4],110,140)
    fmt('zero lambda alphaZ, top -> Higgs',z,t,h)
   t,h=both(fn,z)
   fmt('double zero alphaZ -> top, Higgs',z,t,h)
   if fn==run:
    X=run(t,h,z)
    assert max(abs(integrate(X,-log(MP/t),'RK45')-weak(t,h,z)))<1e-8
    assert max(abs(integrate(weak(t,h,z),log(MP/t),'RK45')-X))<1e-8
