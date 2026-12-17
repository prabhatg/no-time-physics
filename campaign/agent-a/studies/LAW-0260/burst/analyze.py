from math import sqrt,pi
import numpy as np
from scipy.integrate import simpson
G=1552498.707;M=2.435e18;f=sqrt(M*.938272);W=G*G/f;L=9.906731731e-13
T=G*(30/(106.75*pi*pi))**.25;s=4*G**4/(3*T)
def show(*q):print(*(x if type(x)==str else '%.6g'%x for x in q))
X=np.loadtxt('carrier.log')
for y in sorted(set(X[:,0]),reverse=True):
  hist=[]
  for res in (1,2,3):
    u=X[(X[:,0]==y)&(X[:,1]==res)]
    assert len(u)==(101 if res==1 else 201) and max(u[:,-1])<1e-9 and np.min(u[:,3:6])>=0 and np.max(u[:,3:6])<=1
    _,_,p,at,turn,trip,err=u.T
    def integ(n):return 6/pi**2*simpson(p**3*n,x=np.log(p))
    m=f*(L+y);m2=f*2**.25*(L+y*sqrt(2))
    fractions=np.array([integ(at*np.hypot(p,m)),integ(turn*np.hypot(p,m2)),integ(trip*np.hypot(p,m))])/G**4
    show('y,res',y,res,'peak_p_at_turn',p[np.argmax(p**3*turn)],'normerr',max(err),'n',*map(integ,[at,turn,trip,2*turn*(1-turn)]),'energy',*fractions,'stable/eDM',m*integ(turn)/(s*.4374643e-9),'n_tail',integ(turn*(p>1.e4))/integ(turn))
    hist.append([integ(at),integ(turn),integ(trip),*fractions])
  dev=np.max(np.abs(np.array(hist)/np.array(hist)[-1]-1))
  show('worst_rel',dev)
  assert dev<.05
