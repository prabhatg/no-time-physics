"""Offline measurements of Fig. 9. a is green, b magenta. -99 is missing."""
import numpy as np
from pathlib import Path
raw=np.loadtxt(Path(__file__).with_name('pixels.csv'),delimiter=',').reshape(2,46,3,3)
def vec(A):
    return ' '.join('%.6g'%x for x in np.ravel(A))
cy=(np.arange(3),np.array([1,2,0]))
rc=cy[::-1]
def get(a,d,k):
    if d<1 or d>44:return None
    samples=a[d-1:d+2]
    if (samples<0).any():return None
    m=np.median(samples,axis=0)
    return m if k==0 else m.T
def bounds(m,pad):
    lo=np.maximum(m-pad,0)/(108+1)
    hi=(m+pad)/(108-1)
    return lo[cy]**2-hi[rc]**2,hi[cy]**2-lo[rc]**2
for k,a in enumerate(raw):
    candidates=[]
    for d in range(1,45):
        m=get(a,d,k)
        if m is None:continue
        P=(m/108)**2
        score=(P[cy]-P[rc]).mean()
        candidates.append((score,d))
    print('setting',k,'usable',len(candidates),'of 44')
    selected=max(candidates)[1]
    for d in [8,selected]:
        m=get(a,d,k)
        if m is None:continue
        P=(m/108)**2
        print('GHz %.6f offset %d heights'%(6.5+(d-8)/423,d-8),vec(m))
        D=P[cy]-P[rc]
        print('contrast',vec(D),'mean',vec(D.mean()),'collected by column after orientation',vec(P.sum(0)))
        for pad in [3,6]:
            l,u=bounds(m,pad)
            print('pad',pad,'Dlo',vec(l),'Dhi',vec(u),'mean bounds',vec([l.mean(),u.mean()]),'common possible',l.max()<=u.min())
        if d==selected:
            corr=[]
            for delta in [-1,0,1]:
                md=get(a,d+delta,k)
                if md is not None:
                    l,u=bounds(md,3)
                    corr.append((l.mean(),u.mean()))
            print('neighbor envelope',vec([min(x[0] for x in corr),max(x[1] for x in corr)]))
            assert l.mean()>0 and u.mean()<1
