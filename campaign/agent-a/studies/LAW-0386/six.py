"""Numerical evidence conditional on positive slope. LAW-0385 supplies the lip and stable anchor."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ndtr
from scipy.stats import qmc
from locus385 import lip,R,scale,r0,pi,outer
from math import factorial
def bounds():
 # Outer bound after taking the constant and linear Taylor terms of
 # P_j(x) exp(-x) exactly along the rotated ray; P_j for D^j J, j=0,...,3.
 K=pi/24; m=(pi/8).sin()
 Y=[2*K**(j+1)*4**(2+2*j)*factorial(1+2*j)*factorial(3+2*j)/outer**(2+2*j) for j in range(4)]
 far=141*Y[0]+841*Y[1]+R('1290.5')*Y[2]/m**14+80*Y[3]/m**18
 assert far<R('.604')
 r=R('1e-24')
 near=r/(2*scale**2)*(141*62+170)/(1-16*r/scale)
 assert near<R('3e-21')
 # Near .001 for all four reentry witnesses
 a,b,c=R('.6'),R('.05'),R('.016')
 local=r0/(2*scale**2)*((1+2*a+4*b+8*c)*15+a+4*b+12*c)/(1-16*r0/scale)
 assert local<R('.011')
 print('outer, inner, witness inner',*(q.str(8) for q in [far,near,local]))

def reentry():
 # Physical-sheet zero count relative to stable anchor by half-plane charts.
 def chart(w):
  if w.real>0:return 0
  if w.imag>0:return 1
  if w.real<0:return 2
  if w.imag<0:return 3
 v=list(map(R,['-.13626743','-.00423061','-.00348854']))
 p=(R('.02'),R('.03'))
 rays=list(map(R,['2','3.5','4','4.5']))
 def cover(l,h):
  d,e,f,g=lip(l.union(h))
  F=d+p[0]*e+p[1]*f
  L=v[0]*e+v[1]*f+v[2]*g
  row=[chart((F+t*L)*F.conjugate()) for t in rays]
  if None not in row:return [row]
  assert h-l>R('1e-14')
  m=(h+l)/2
  return cover(l,m)+cover(m,h)
 A=cover(r0,outer)
 print('reentry cells',len(A))
 for t,z,n in zip(rays,zip(*A),[0,1,0,1]):
  turns=[((b-a+2)%4)-2 for a,b in zip(z,z[1:])]
  assert z[0]==z[-1]==0 and min(turns)>=-1 and sum(turns)==-4*n
  print('t',float(t),'off-cut zeros',2*n)



# Angular change only, fitted in a pilot to reduce quadrature variance.
p=np.array([.02,.03,0.])
M=np.array([[.158,.0064,.0047],[0.,.0058,-.00022],[0.,0.,.00135]])
anchor=1+p.sum()
q,w=np.polynomial.legendre.leggauss(24)
q=(1+q)/2
w=w/2

def grid():
 x=np.r_[np.geomspace(1e-24,1,320,endpoint=False),np.arange(1,128,.0625),
         np.arange(128,256,.25),np.arange(256,513,1.)]
 d,e,f,g=np.array([[complex(v) for v in lip(t)]for t in x]).T
 return x,np.array([e,f,g])/(d+p[0]*e+p[1]*f)
def prepare(x,H):
 h=np.diff(x)
 return H.imag.copy(order='C'),CubicSpline(x,H,axis=1).c*h[None,:,None]**np.arange(3,-1,-1)[:,None,None]
def rays(v,tab,m):
 # Every negative-real crossing of H gives a radius. Track both signs.
 Im,C=tab
 n=len(v)
 J=v@Im
 k,j=np.where(np.signbit(J[:,1:])!=np.signbit(J[:,:-1]))
 sgn=np.sign(J[k,j+1]-J[k,j]).astype(int)
 u=J[k,j]/(J[k,j]-J[k,j+1])
 a,b,c,d=np.einsum('ijn,jn->ij',C[:,j,:],v[k])
 for _ in range(3):
  u=np.clip(u-(((a*u+b)*u+c)*u+d).imag/((3*a*u+2*b)*u+c).imag,0,1)
 U=(((a*u+b)*u+c)*u+d).real
 A=(v*v).sum(axis=1)
 B=v@p
 tmax=(np.sqrt(B**2+A*(100-p@p))-B)/A
 tmax=np.minimum(tmax,(anchor-1e-12)/np.maximum(1.e-50,-v.sum(1)))
 keep=U < -1/tmax[k]
 k,sgn,t=k[keep],sgn[keep],-1/U[keep]
 k=np.r_[k,np.arange(n)]
 t=np.r_[t,tmax]
 sgn=np.r_[sgn,np.zeros(n,dtype=int)]
 order=np.lexsort((t,k))
 k,t,sgn=k[order],t[order],sgn[order]
 idx=np.r_[True,k[1:]!=k[:-1]]
 cs=np.r_[0,np.cumsum(sgn)]
 level=cs[:-1]-cs[:-1][idx][k]
 assert level.min()>=0
 start=np.where(idx,0,np.roll(t,1))
 stable=level==0
 nreturn=np.sum(stable)-n
 j=k[stable]; l=start[stable]; r=t[stable]
 t=l[:,None]+(r-l)[:,None]*q
 density=np.exp(-.5*(p@p+t*(2*B[j,None]+A[j,None]*t)))
 mass=(r-l)*((density*t**(m-1))@w)
 return np.bincount(j,mass,minlength=n),nreturn
def run(v,tab,m,T):
 out=[rays(v[k:k+512],tab,m) for k in range(0,len(v),512)]
 coeff=(2*np.pi if m==2 else 4*np.pi)*np.linalg.det(T)/(2*np.pi)**(m/2)/ndtr(1/np.sqrt(m))
 return coeff*np.mean(np.concatenate([t for t,n in out])),sum(n for t,n in out)
def samples(seed,pow2):
 z,y=qmc.Sobol(2,seed=seed).random_base2(pow2).T
 z=2*z-1;phi=2*np.pi*y
 r=np.sqrt(1-z*z)
 return np.column_stack((r*np.cos(phi),r*np.sin(phi),z))@M
if __name__=='__main__':
 bounds();reentry()
 x,H=grid()
 fine=prepare(x,H)
 T=np.diag([.1,.02])
 phi=np.arange(16384)*2*np.pi/16384
 v=np.column_stack((.1*np.cos(phi),.02*np.sin(phi),np.zeros_like(phi)))
 Z5,r=run(v,fine,2,T)
 print('degree 5 numerical control %.9g returns %d'%(Z5,r),flush=True)
 assert abs(Z5-.00064172038)<2e-9
 for j in [4,2,1]:
  tab=prepare(x[::j],H[:,::j])
  z,r=run(samples(386,14),tab,3,M)
  print('zoom step',j,'Z6 %.9g returns %d'%(z,r),flush=True)
 scores=[]
 for i in range(8):
  z,r=run(samples(i+1386,17),fine,3,M)
  print('scramble',i,'Z6 %.9g returns %d'%(z,r),flush=True)
  scores.append(z)
 mean=np.mean(scores)
 print('degree 6 mean %.9g replicate SE %.5g Z5/Z6 %.5g'%(mean,np.std(scores,ddof=1)/np.sqrt(len(scores)),Z5/mean))
