"""Gauge-only thermodynamic integration at each fixed order."""
from pathlib import Path
from scipy.integrate import simpson
from score import *
import sys
root=Path(sys.argv[1])
def passage(data):
    vals=data.reshape(16,128,3)
    x=vals.mean(1)
    errors=vals.reshape(16,8,16,3).mean(2).std(1,ddof=1)/np.sqrt(8)
    f=np.r_[0,x[:,0]]
    s=simpson(f,dx=1/16); sc=simpson(f[::2],dx=1/8)
    return np.r_[s,f[-1]-s,f[-1]-sc,x[-1],errors[-1]],np.c_[x,errors]
scores=np.loadtxt('score.log',skiprows=1)
print('d N seed smeared meanBounds relativeWidth successCount maxWidth')
for d in [2,4]:
 for n in [81,256,625]:
  for s in [0,1]:
    a=scores[(scores[:,0]==d)&(scores[:,1]==n)&(scores[:,2]>=0)&(scores[:,3]==s)]
    x,y=a[:,10],a[:,11]
    width=(y-x)*2/(x+y)
    print('bracket',d,n,s,fmt([x.mean(),y.mean(),width.mean(),sum(width<.1),width.max()]))
print('case logZ D D_half endpoint mean_cos1 mean_cos2 errors[C,cos1,cos2] relDrift relQuad')
for f in sorted(root.glob('*.dat')):
    d,n,g,s=map(int,f.stem.split('-'))
    a=np.loadtxt(f)
    k=scores[np.all(scores[:,:4]==np.array([d,n,-g,s]),axis=1)][0]
    vals=[]
    for passid in range(2):
        v=a[a[:,0]==passid]
        idx=np.lexsort((v[:,2],v[:,1]))
        assert np.array_equal(v[idx,1],np.repeat(np.arange(1,17),128))
        z,stats=passage(v[idx,3:])
        print(f.stem,passid,fmt(z))
        vals.append(z)
        for t,b in enumerate(stats,1):
            print('beta',f.stem,passid,t,fmt(b))
    y=np.mean(vals,0)
    drift=abs(vals[0][1]-vals[1][1])/y[1]
    quad=max(abs(x[1]-x[2]) for x in vals)/y[1]
    print('est',f.stem,fmt(np.r_[y,drift,quad]),'indep',fmt(k[9:12]))
