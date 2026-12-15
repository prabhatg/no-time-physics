"""Model-level generator, no score access. Set LAW_RAW to retain decision arrays in the scorer."""
import numpy as np
from math import pi
N=32768
zobs=np.loadtxt('desi.txt',usecols=(1,))
D0=.69991
amps=(1.,.5,.08*pi,.16*pi)
def grid(r):
 nodes=np.log1p(np.r_[0,zobs])
 return np.expm1(np.r_[np.concatenate([np.linspace(a,b,r,endpoint=False) for a,b in zip(nodes,nodes[1:])]),nodes[-1]])
def matter(z):
 return (.3+.00009*(1+z))*(1+z)**3
def step(C,h,a4):
 # raw moments of past conformal distance R in measure a^4 d eta
 m,j,k,l=C
 return (m+a4*h,j+h*(m+a4*h/2),k+h*(2*j+h*(m+a4*h/3)),
         l+h*(3*k+h*(3*j+h*(m+a4*h/4))))
def reference(a):
 # 16384 panels, midpoint a^4, conformal step by midpoint rule
 u=np.linspace(0,a,16385);b=(u[1:]+u[:-1])/2
 dt=(a/16384)/np.sqrt(.00009+.3*b+D0*b**4)
 d=dt[::-1].cumsum()[::-1]-dt/2
 w=b**4*dt
 return [w.sum(),w@d,w@(d**2+dt**2/12),w@(d**3+d*dt**2/4)]
def fixed(z):
 x=np.array([reference(1/(1+u))[3] for u in z])*4*pi/3
 assert np.all(np.diff(x)<0)
 return x
def initial():
 # exact prehistory in radiation plus matter, Gauss-Legendre integrates polynomials
 t,g=np.polynomial.legendre.leggauss(8)
 L=2/(1100*(np.sqrt(.00009+.3/1100)+np.sqrt(.00009)))
 eta=L*(t+1)/2
 a=np.sqrt(.00009)*eta+.3/4*eta**2
 return [(g@(a**4*(L-eta)**k))*L/2 for k in range(4)]
def generate(model,index,level):
 r=(8,32,128)[level]
 rng=np.random.Generator(np.random.PCG64(167000+100*model+10*index+level))
 A=amps[index]
 z=grid(r)
 if model==0:
  x=fixed(z)
  Y=np.empty((len(z),N));Y[0]=D0
  for i,d in enumerate(np.diff(1/x)):
   Y[i+1]=Y[i]+A/3*np.sqrt(d)*rng.standard_normal(N)
  return z,Y
 # Increasing a. No backsteps or seed replacements after death.
 early=np.geomspace(1100,1+z[-1],32*r+1)[:-1]-1
 u=np.r_[early,z[::-1]];M=matter(u)
 Y=np.full((len(z),N),np.nan)
 C=np.array(initial())[:,None]*np.ones(N)
 x=4*pi/3*C[3]
 S=np.sqrt(x)*rng.standard_normal(N) if model==1 else np.zeros(N)
 ids=np.arange(N)
 for i in range(len(u)):
  D=A*S/(3*x)
  if i>=len(early):Y[len(u)-1-i,ids]=D
  if i+1==len(u):break
  P=M[i]+D
  mask=P>0
  if not mask.all():
   ids=ids[mask];P=P[mask];S=S[mask];x=x[mask]
   C=[c[mask] for c in C]
  if not len(ids):break
  deta=(u[i]-u[i+1])/np.sqrt(P)
  C=step(C,deta,1/((1+u[i])*(1+u[i+1]))**2)
  V=4*pi/3*C[3]
  assert np.all(V>x)
  S+=np.sqrt(V-x)*rng.standard_normal(len(ids))
  x=V
 return z,Y
