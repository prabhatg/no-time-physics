"""Cross-check the two limiting angular factors with isolated-point screening."""
import numpy as np
from math import pi
rng=np.random.default_rng(185604)
print('limiting number and area %.9g %.9g'%(3*pi,9*pi*pi/16))
for n in [32,128,512,2048,8192,32768]:
    rows=[]
    for rep in range(512):
        s=rng.random(n)**.25/2
        t=np.where(rng.random(n)<.5,s,1-s)
        r=s*rng.random(n)**(1/3)
        v=rng.standard_normal((n,3))
        v*=((r/np.linalg.norm(v,axis=1))[:,None])
        # Omitted point has isolation probability at most exp(-40).
        h=(t*t-r*r)**2+((1-t)**2-r*r)**2
        cand=np.where(h*(n-1)<=40)[0]
        out=[]
        # Direct differences avoid cancellation on the diagonal
        for i in cand:
            if not np.any((t-t[i])**2>sum((v[:,j]-v[i,j])**2 for j in range(3))):
                out.append(i)
        p=v[out]
        rows.append([len(p),(len(p)*np.sum(p*p)-(p.sum(0)**2).sum())/4])
    print(n,'means/se',*('%.8g'%x for x in [*np.mean(rows,0),*np.std(rows,0,ddof=1)/np.sqrt(len(rows))]))
