import os
import search
import importlib
import numpy as np
for K in (8,10,12,14,16,20,24,28,32):
    os.environ['TERMS']=str(K)
    s=importlib.reload(search)
    for b in range(1,3):
        c=np.eye(K)[b-1]*2/b**2
        for M in [64,128,256,512,1024]:
            ok,c,y=s.search(c,M)
        P,Q=s.make(4096)
        f=P@(s.kk*c);d=Q@(s.kk*c)
        print(K,b,ok,'%.9f %.9f %.8f %.8f'%(y[-1]**.5,*s.dense(c),s.soft(tuple(y))[0]),'zeros',np.flatnonzero(d[1:-1]*d[2:]<0),flush=True)
        print(' '.join('%.15f'%x for x in c),flush=True)
