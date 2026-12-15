import numpy as np,sys
from pathlib import Path
np.seterr(all='ignore')
root=Path(sys.argv[1])
def energies(x):
 u=x[:,:-2];v=x[:,1:-1];w=x[:,2:];E=np.arccosh(np.where((u>0)&(v>0)&(w>0),(u+w)/(2*v),np.nan))
 M=E[:,:,[0,0,0,0,5,5,0]];s=E[:,:,[1,2,3,4,6,7,8]]
 speed=np.sqrt(s*s-M*M)/(2*np.pi/L*np.sqrt([1,2,4,8,1,2,2]))
 return np.concatenate([E,speed,(2*E[:,:,5]-E[:,:,0])[...,None]],axis=2)
def score(x):
 b=x.reshape(6,8,*x.shape[1:]).mean(1);m=b.mean(0)
 return energies(m[None])[0],np.sqrt(5)*energies((6*m-b)/5).std(0)
def fmt(x,y):
 return ' '.join(['%.5g(%.2g)'%(v,e) for v,e in zip(x,y)])
def limit(t):
 x=1-2/3*np.sin(np.pi/L)**2
 return np.arccosh(1+3*((1+.01/1.5)/x**t-1))
for path in sorted(root.glob('s*/*.shell')):
 L,T,hot=map(int,path.stem.split('-'));beta=int(path.parent.name[1])
 a=np.loadtxt(path)[:,1:].reshape(49,T//2+1,9)
 e=np.array([limit(k) for k in [0,1,2]])
 for k in range(3):
  t=np.arange(T//2+1)
  expected=(np.exp(-e[k]*t)+np.exp(-e[k]*(T-t)))/(1-np.exp(-e[k]*T))
  assert np.max(abs(a[0,:,5+k]/a[0,0,5+k]-expected/expected[0]))<1e-8
 assert np.all(a[:,:,0]+2e-9>=a[:,:,5]**2)
 assert np.max(abs(a[0,:,1]-a[0,:,5]*a[0,:,6]))<1e-7
 m,s=score(a[1:]);print('beta L T start',beta,L,T,hot)
 print('P0 P100 P110 P200 P220 D0 D100 D110 split110 then vP100 vP110 vP200 vP220 vD100 vD110 vSplit110 Delta')
 print('free center 2',np.round(energies(a[:1])[0,1],5))
 for j in range(min(5,len(m))):
  print(j+1,fmt(m[j],s[j]))
 print('bound meanD^2/meanP by lag',np.round(a[1:,:,5].mean(0)**2/a[1:,:,0].mean(0),6))
