import run as r
import numpy as np
from math import pi,sqrt
from scipy.special import logsumexp
raw=r.march
def capture(n,*args):
 global out
 ret=raw(n,*args)
 out=args[6][0:2*n**3].reshape(2,n,n,n)
 return ret
r.march=capture
def calc(n,t):
 k0=.005
 row,arr,_=r.run((0,(n,k0,.02,254,1,4,.08,.1,1,t)))
 a=np.fft.fftfreq(n)*n
 ks=np.array(np.meshgrid(a,a,a,indexing='ij'))
 k=np.linalg.norm(ks,axis=0)*k0
 kn=np.sqrt(np.sum((k0*n/pi*np.sin(ks*pi/n))**2*(1+np.sin(ks*pi/n)**2/3),axis=0))
 X,V=np.fft.fftn(out,axes=(1,2,3))/n**3
 grad=np.fft.ifftn(1j*k0*ks*X*n**3,axes=(1,2,3)).real
 tensor=np.fft.fftn(32*grad[:,None]*grad[None,:],axes=(2,3,4))/n**3
 P=np.eye(3)[:,:,None,None,None]-ks[:,None]*ks[None,:]*k0**2/np.maximum(k*k,1.e-30)
 TT=np.einsum('ik...,kl...,jl...->ij...',P,tensor,P,optimize=True)-.5*P*np.einsum('kl...,kl...->...',P,tensor)
 power=np.sum(abs(TT)**2,axis=(0,1))
 mask=(k>0)&(k<=.020001)
 vacuum=(r.mi/r.v0)**2*(k0/(2*pi))**3
 print('run',n,t,'vacuum',16*vacuum*kn[mask].sum(),'ledgerError',row[22],'mean',out[0].mean(),'std',out[0].std(),'w',arr[-1,4]-arr[-1,5]/3-arr[-1,6],'max',row[27])
 for i in range(1,10):
  j=(k/k0>i-.5)&(k/k0<=i+.5)
  x=X[j];v=V[j];m=kn[j]
  xx=np.sum(abs(x)**2);vv=np.sum(abs(v)**2);xv=np.real(np.vdot(x,v))
  occupation=np.mean((abs(v)**2/m+m*abs(x)**2)/(2*vacuum))
  print('shell',i,*['%.7g'%q for q in [xx,vv,xv,xv/sqrt(xx*vv),occupation,power[j].sum()]])
 return arr
for n,t in [(16,250),(24,250),(24,330),(12,500),(16,500)]:
 a=calc(n,t)
 if t==500:
  for start in [280,330,380,430]:
   j=(a[:,0]>=start)&(a[:,0]<start+50)
   t1=a[j,0];w=a[j,4]-a[j,5]/3-a[j,6]
   print('window',start,np.trapezoid(w,t1)/(t1[-1]-t1[0]),max(a[j,15]),max(a[j,5]))
redshift=2.34865e-13/619.165*(3.91/106.75)**(1/3)
for k in [.005,.01,.02,.4]:
 print('GW proxy',k,redshift*r.mi*k/4.135667696e-24,1.67e-5*(r.H/k)**2)
s=np.genfromtxt('cold.log',names=True).view(np.recarray)
for R in [0,.5,1]:
 h=s[(s.r==R)&(s.step==.09)&(s.Gfactor==1)]
 for rate in [-1,.1,1,10]:
  x=h[(h.rate==rate)&(h.mode==0)]
  y=s[(s.r==R)&(s.rate==rate)&(s.step==.18)]
  print('R rate center min max refinement spread area',R,rate,x.cold[0],min(x.cold),max(x.cold),float(y.cold[0]/x.cold[0]-1),np.ptp(x.area))
 x=h[(h.rate==-1)&((h.id==0))]
 print('EOS',R,x.cold)
 def slope(a):return np.log(a[1]/a[0])/np.log(1.0001/.9999)
 dg=slope(s.cold[(s.r==R)&(s.Gfactor!=1)])
 db=slope(s.cold[(s.r==R*.9999)|(s.r==R*1.0001)]) if R else 0
 print('conditional rapid partials and Fisher',dg,db,np.outer([dg,db],[dg,db])*1.e4)
 for sig in [.01,.1]:
  print('log evidence relative to perfect point',sig,logsumexp(-.5*(np.log(x.cold)/sig)**2)-np.log(len(x)))
