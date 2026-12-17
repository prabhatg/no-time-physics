"""Generate localized trial amplitudes and expose unsupported settings. No proof role."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
import sys
def search(L,M,muL):
 a=np.pi/4;V=L*M**2*a**3;mu=muL/(L*a)
 i=np.arange(L);t=2*np.pi*i/L
 k=2*np.sin(t/2)/a
 w=np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(t))-2)/a
 light=np.arccosh(9/(2+np.cos(t))-2)/a
 y,z=np.triu_indices(M//2+1)
 d=lambda y:1+(y%(M//2)!=0).astype(int)
 deg=d(y)*d(z)*(1+(y!=z).astype(int))
 theta=2*np.pi*np.arange(M)/M
 ky=2*np.sin(theta/2)/a
 ly=np.arccosh(9/(2+np.cos(theta))-2)/a
 s=ky[y]**2+ky[z]**2
 pot=[];bare=[];jz=[];fn=[];cloud=[]
 for j in i[:L//2+1]:
  om=np.sqrt(light[j]**2+ly[y]**2+ly[z]**2+mu**2)
  u=k[j]**2+s
  m=u>0
  bare.append((deg[m]/u[m]).sum()/(8*V))
  pot.append((deg[m]/(u[m]+mu**2)).sum()/(8*V)+(1/(8*V*mu**2) if mu and not j else 0))
  g=deg[m]*s[m]/(16*V*u[m]*om[m])
  ids=(om[m]*4096).astype(int)
  weight=np.bincount(ids,weights=g)
  o=np.bincount(ids,weights=om[m]*g)
  o=o[weight>0]/weight[weight>0];g=weight[weight>0]
  if not j and mu:o=np.r_[o,mu];g=np.r_[g,1/(16*V*mu)]
  cloud.append((o,g))
 J=np.array([(w-np.roll(w,j))/k[j] if j else (2+np.cosh(a*w))*np.sin(t)/((2+np.cos(t))*np.sinh(a*w)) for j in i])
 A=np.array(pot+pot[-2:0:-1]);A0=np.array(bare+bare[-2:0:-1])
 r=1+int(np.sqrt(L//2))
 v=np.cos(r*t)-np.cos((r+1)*t)
 scale=A0@v/(A@v)
 contact=(A0-scale*A)@(1-np.cos(t))
 print('setup',L,M,muL,scale,contact,file=sys.stderr)
 A=scale*A+contact/L
 U=A[(i[:,None]-i)%L]
 for k0 in [0,L//8]:
  P=2*k0
  cap=.706*np.minimum(np.minimum(i,L-i)*8/L,2.) if P else np.zeros(L)
  cost=8/L*(.27 if P else (.30 if mu else .60))
  shift=np.array([scale*np.sum(g/(o-cap[j]-cost)) for j,(o,g) in enumerate(cloud+cloud[-2:0:-1])])@J**2
  x=w[k0]
  for low in [False,True]:
   for _ in range(8):
    x=w[k0]-sum(J[j,k0]**2*scale*np.sum(g/(o+w[k0-j]-x-(shift[k0-j] if low else 0))) for j,(o,g) in enumerate(cloud+cloud[-2:0:-1]))
   print('line',P,low,x,'tail min',min(w-shift+2*cost-cap)-x+cap[k0],file=sys.stderr)

  H=np.diag(w+w[P-i])-U
  Z=H.copy()
  top=(1.9945 if not P else 2.8205) if M>=L//2 else eigh(H,subset_by_index=(0,0))[0][0]
  for j in i:
   o,g=cloud[min(j,L-j)]
   delta=w+w[(P-j-i)%L]-top-min(np.fft.fft(A).real)
   mn=min(o);bins=np.geomspace(.0001,16,110)
   F=(g/(bins[:,None]+(o-mn))).sum(axis=1)
   r=scale*CubicSpline(np.log(bins),F)(np.log(delta+mn))
   x=(i+j)%L
   Z[x,x]-=r*J[j,x]**2
   Z[i,i]-=r*J[j,P-i]**2
   Z[x,i]+=r*J[j,x]*J[j,P-i]
   Z[i,x]+=r*J[j,x]*J[j,P-i]
  vals,VV=eigh(Z,subset_by_index=(0,1))
  p=VV[:,0]/VV[k0,0]
  print('pair',P,*vals,file=sys.stderr)
  print(*[int(round(1e8*v)) for v in np.roll(p,-k0)[:L//2+1]],flush=True)
search(*map(int,sys.argv[1:]))
