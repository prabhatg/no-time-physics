"""One common triangle for the two mass subtractions. Numerical only."""
from dressed import Model,triangle,e2,moments,A,C,series
from ast import literal_eval
import numpy as np
from scipy.special import roots_legendre
pi=np.pi
data={}
for row in open('real.log'):
 _,j,t,L=row.split(maxsplit=3)
 data[int(j),int(t)]=np.mean(literal_eval('['+L.replace(') (','),(')+']'),axis=1)/1e14

def spectrum(model,N,eta):
 X,W=roots_legendre(N)
 h=(1+X)/2
 beta=1-h*h
 theta=h*pi/2
 y=np.sin(theta)**2
 result=[]
 j=model.j
 for i,(a,b) in enumerate([(1/j,1/j),(1/j,1),(1,1)]):
  L=(a+b)**2;K=(a-b)**2
  def H(x):
   R=4/(1-x*x)
   v=x*np.sqrt((R-L)*(R-K))/(R-a*a-b*b)
   return 2*x*R/(R-a*a-b*b)*np.arctanh(v)/v
  weight=h*W
  B=beta*H(beta)
  def low(t):
   return np.sum(weight*B*2/(4-np.asarray(t)[...,None]*(1-beta**2)),axis=-1)
  def high(t):
   z=np.sqrt(1-4/t)
   I=H(z)
   return (2*np.sum(weight*(B-(z*I)[:,None])/(beta**2-z[:,None]**2),axis=-1)+I*(-2*np.arctanh(z)+1j*pi))/t
  u,v=[(j,j),(j,1),(1,1)][i]
  assert abs(low(float(model.n))-float(triangle(model.tag,u,v)))<2e-8
  for below in (True,False):
   if below and L==4:continue
   depth=eta if below and L<float(model.n) else 0
   start,end=(L,4) if below else (4,20)
   t=start+(end-start)*(y-4j*depth*y*(1-y))
   jac=pi/4*W*(end-start)*np.sin(2*theta)*(1-4j*depth*(1-2*y))
   V=low(t)**2 if below else abs(high(t))**2
   rho=(1+(i==1))*(float(e2)/(2*pi**2*4**i))**2*((t-L)*(t-K))**1.5/(64*pi**2*t)
   result.append((t,jac*V*rho))
 T,V=(np.concatenate(q) for q in zip(*result))
 n=float(model.n)
 c=(V/(T-n)).sum()
 err=abs(c.imag-float(sum(model.terms)[0].imag))
 if err>=2e-9:print('failed optical check',model.tag,model.j,N,'%.6g'%err)
 if N>=192:assert err<2e-9
 def calc(s):
  f=model.channels[0].sigma(series(C(s)),2)
  return complex(f[0])-float(model.base)+(V/(T-s)).sum()-c.real, complex(f[1])+(V/(T-s)**2).sum()
 return c.real,calc
def solve(m,H,N,eta):
 n=float(m.n)
 c,calc=spectrum(m,N,eta)
 results=[]
 for label,w,Z in [('free',H*0,0),('linear',H,0),('contact',H,.04)]:
  s=n
  for _ in range(7):
   x,d=calc(s)
   z=s-n
   x+=Z*z+sum(a*z**(l+1) for l,a in enumerate(w))
   d+=Z+sum((l+1)*a*z**l for l,a in enumerate(w))
   s=s-x/d
  assert abs(x)<1e-13
  r=1/d
  results.extend([c,np.sqrt(s).real-float(m.m),-2*np.sqrt(s).imag/(2-float(m.m)),r.real,r.imag])
  print(m.tag,m.j,N,eta,label,*['%.8g'%a for a in results[-5:]])
 return np.array(results)
for j in (2,4):
 for U,L in moments(j):
  if U!=20:continue
  for t in (150,199):
   m=Model(t,j)
   H=(data[j,t]+data[1,t]/16+np.array([float(x.mid()) for x in L[t,1]]))[:4]
   f,g,h=[solve(m,H,N,e) for N,e in ((96,.1),(192,.15),(384,.11))]
   print('absolute drift',*['%.3g'%max(abs((l-h).reshape(3,5)[:,k])) for l in (f,g) for k in range(5)])
