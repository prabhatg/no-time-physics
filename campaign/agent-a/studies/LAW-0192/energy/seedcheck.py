"""Independent exact integer null tests using the reviewer's sampling order."""
from pathlib import Path
import sys,json
import numpy as np
from fractions import Fraction as F
for n,target in [(256,[0]),(512,[1,5]),(1024,[2])]:
    rng=np.random.default_rng(20261215)
    for s in range(max(target)+1):
        pts=[]
        while len(pts)<n:
            xyz=rng.uniform(-1,1,(4*n,4))
            pts.extend(xyz[np.abs(xyz[:,0])+np.linalg.norm(xyz[:,1:],axis=1)<=1].tolist())
        rng.normal(size=n)
        if s not in target:continue
        q=json.loads((Path(sys.argv[1])/f'{n}_{s}.json').read_text())
        assert len(q)==n and all(type(v)==int for v in q)
        X=sorted(pts[:n])
        d=max(t.as_integer_ratio()[1] for row in X for t in row)
        p=[[int(F(t)*d) for t in row] for row in X]
        future=[0]*n;past=[0]*n
        for i,(t,x,y,z) in enumerate(p):
            for j in range(i+1,n):
                u,a,b,c=p[j]
                if (u-t)**2>(x-a)**2+(y-b)**2+(z-c)**2:
                    future[i]|=1<<j;past[j]|=1<<i
        out=[0]*n;H=K=0
        for i,(t,x,y,z) in enumerate(p):
            row=future[i]
            while row:
                bit=row&-row;row^=bit
                j=bit.bit_length()-1
                if future[i]&past[j]:continue
                u,a,b,c=p[j]
                out[i]+=q[j];out[j]-=q[i]
                H+=q[i]*q[j]*(t*a-u*x);K+=q[i]*q[j]*(x*b-a*y)
        assert H*K and not any(out)
        print(n,s,'valid null witness for 01,12')
