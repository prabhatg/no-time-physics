import numpy as np,sys,csv
from pathlib import Path
np.seterr(all='ignore')
root=Path(sys.argv[1])
def jk(x,fn,k=8):
 b=x.reshape(-1,k,*x.shape[1:]).mean(1); avg=b.mean(0)
 z=fn((len(b)*avg-b)/(len(b)-1))
 return fn(avg[None])[0],np.sqrt(len(b)-1)*z.std(0)
def collect(a):
 return ' '.join('%.5g(%.2g)'%(m,s) for m,s in zip(*a))
def tau(x):
 d=x-x.mean();a=np.correlate(d,d,'full')[len(d)-1:]/sum(d*d);t=.5
 for j in range(1,len(d)-1,2):
  if a[j]+a[j+1]<=0:break
  t+=a[j]+a[j+1]
 return round(t,3)
def calc(c):
 # c[batch,ray,t,8]; M=(00,01,11) with unnormalized exchange+reverse
 a=c[...,0];b=c[...,1];d=c[...,2]
 x=a[:,:,1];y=b[:,:,1];z=d[:,:,1];D=x*z-y*y
 B=a[:,:,2]*z+d[:,:,2]*x-2*b[:,:,2]*y
 lam=(B+np.sqrt(B*B-4*D*(a[:,:,2]*d[:,:,2]-b[:,:,2]**2)))/(2*D)
 r=(b[:,:,2]-lam*y)/(lam*z-d[:,:,2])
 v=(a+2*b*r[...,None]+d*r[...,None]**2)
 v=np.where(((x>0)&(D>0)&(lam>0)&(lam<=1))[...,None],v,np.nan)
 f=np.concatenate((c[:,:,:,[0,3,4,5,6,7]],v[...,None],c[:,:,:,[2]]),axis=-1)
 l,m,h=f[:,:,0:3],f[:,:,1:4],f[:,:,2:5]
 E=np.arccosh(np.where((l>0)&(m>0)&(h>0),(l+h)/(2*m),np.nan))
 k=np.array([0,1,2,4,8])**.5*2*np.pi/L
 gap=np.sqrt(E**2-E[:,:1]**2)
 gap[:,:,:,3:6]=E[:,:,:,3:6]
 sp=gap/k[None,:,None,None]
 # local pair vs photon a,b, charge vs photon a,b, pair vs charge, GEVP vs photon a
 ratios=sp[:,:,:,[0,0,1,1,0,6]]/sp[:,:,:,[3,4,3,4,1,3]]
 return np.concatenate((E,sp,ratios,(2*E[:,:,:,1]-E[:,:,:,0])[...,None]),axis=-1)
names='pair Dirac fixed gammaA gammaB stress gevp string'.split()
head=['b','L','T','hot','heavy','ray','t']
cols=names+['v'+k for k in names]+'pA pB dA dB pD gA delta'.split()
table=csv.writer(open('scores.csv','w'),lineterminator='\n')
table.writerow(head+[s for u in cols for s in (u,u+'err')])
sums={};gate=[];vacs={}
for path in sorted(root.glob('b*/*.corr')):
 beta=int(path.parent.name[-1]);L,T,hot=map(int,path.stem.split('-'));id=[beta,L,T,hot]
 obs=np.loadtxt(path.with_suffix('.obs'))
 print('case',id,len(obs),'accept P density S',collect(jk(obs[:,1:5],lambda x:x)))
 print('flux accepted',sum(obs[:,6]!=0),'changes',np.any(np.diff(obs[:,7:].round(),axis=0),1).sum(),'means',obs[:,7:].mean(0).round(3))
 vacs[beta,L,T,hot]=jk(6*(1-obs[:,2]),lambda x:x)
 for heavy in [0,1]:
  f=path.with_suffix('.heavy' if heavy else '.corr')
  if not f.exists():continue
  raw=np.loadtxt(f);n=len(raw);assert n==32 if heavy else n==len(obs)
  x=raw[:,3:].reshape(n,5,T//2+1,8)
  assert (x[:,0,:,0]*L**3+1e-9>=x[:,0,:,3]**2).all()
  if not heavy:
   print('residual quantiles',np.quantile(raw[:,1],[.5,.95,1]).round(8),'tau P pair d A B',tau(obs[:,2]),*[tau(x[:,1,1,j]) for j in (0,3,5,6)])
   print('mean C t0..4, lag1 pair matrix eigenvalues')
   for j in range(3):
    u=x[:,j].mean(0)
    print(j,u[:5].round(8),np.linalg.eigvalsh(u[1,[0,1,1,2]].reshape(2,2)).round(7))
  m,e=jk(x,calc)
  for j,ray in enumerate(['000','100','110','200','220']):
   for lag in range(3):
    table.writerow([*id,heavy,ray,lag+1,*[f'{z:.9g}' for a in zip(m[j,lag],e[j,lag]) for z in a]])
  print('heavy',heavy,'pair mass,dressed,static,GEVP,delta at 2',collect([a[0,1,[0,1,2,6,-1]] for a in (m,e)]))
  for j in [1,2]:
   print(j,'vP vD vA vB pA pB dA dB pD at 2',collect([a[j,1,[8,9,11,12,16,17,18,19,20]] for a in (m,e)]))
  if not heavy:
   gate.append(np.stack([a[1:3,1:3,16:21] for a in [m,e]]))
   for k in [4,16]:
    mm,ee=jk(x,calc,k);print('block',k,'ratio err100,110 at 2',ee[1:3,1,16:21].round(5))
g=np.array(gate);m=g[:,0];e=g[:,1]
print('ratios, finite, two-error pass per column',m[...,0].size,np.isfinite(e).sum((0,1,2)),(abs(m-1)+2*e<.01).sum((0,1,2)))
print('simultaneous counts',np.all(abs(m-1)+2*e<.01,axis=-1).sum())
for L in [4,6,8]:
 for hot in [0,1]:
  a,b=vacs[2,L,12,hot];u,v=vacs[4,L,12,hot]
  print('free energy per fine site L hot low high trapezoid',L,hot,round(2*u,6),round(2*a,6),round(a+u,6),round(np.hypot(b,v),6))
