"""Trial vector search only. No floating inequality used for certification."""
import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
def search(L):
 a=np.pi/4;V=(L*a)**3
 i=np.arange(L);t=2*np.pi*i/L
 k=2*np.sin(t/2)/a
 w=np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(t))-2)/a
 light=np.arccosh(9/(2+np.cos(t))-2)/a
 y,z=np.triu_indices(L//2+1)
 d=lambda y:1+(y%(L//2)!=0).astype(int)
 deg=d(y)*d(z)*(1+(y!=z).astype(int))
 s=k[y]**2+k[z]**2
 pot=[];jz=[];fn=[]
 for j in i[:L//2+1]:
  om=np.hypot(light[j],np.hypot(light[y],light[z]))
  u=k[j]**2+s
  m=u>0
  pot.append((deg[m]/u[m]).sum()/(8*V))
  ids=(om[m]*2048).astype(int)
  g=np.bincount(ids,weights=deg[m]*s[m]/(16*V*u[m]*om[m]))
  o=(np.arange(len(g))+.5)/2048
  a0=min(o[g>0])
  bins=np.geomspace(.0005,16,94)
  F=(g[g>0]/(bins[:,None]+(o[g>0]-a0))).sum(axis=1)
  fn.append((a0,CubicSpline(np.log(bins),F)))
 for j in i:
  jz.append((w-np.roll(w,j))/k[j] if j else (2+np.cosh(a*w))*np.sin(t)/((2+np.cos(t))*np.sinh(a*w)))
 A=np.array(pot+pot[-2:0:-1]);U=A[(i[:,None]-i)%L]
 J=np.array(jz)
 for k0 in [0,L//8]:
  P=k0*2
  H=np.diag(w+w[P-i])-U
  for top in ([1.9946] if not k0 else [2.8205]):
   Z=H.copy()
   for j in i:
    delta=w+w[(P-j-i)%L]-top-min(np.fft.fft(A).real)
    b,f=fn[min(j,L-j)]
    r=f(np.log(delta+b))
    x=(i+j)%L
    Z[x,x]-=r*J[j,x]**2
    Z[i,i]-=r*J[j,P-i]**2
    Z[x,i]+=r*J[j,x]*J[j,P-i]
    Z[i,x]+=r*J[j,x]*J[j,P-i]
   E,VV=eigh(Z,subset_by_index=(0,2))
   p=VV[:,0]/VV[k0,0]
   print(L,k0,E,p[k0:k0+7],max(abs(p)),file=sys.stderr)
   print(*[int(round(1e7*v)) for v in np.roll(p,-k0)[:129]])
for L in (384,512):search(L)
