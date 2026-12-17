"""Extract aggregate moments from LAW-0270 wave replay, before scratch cleanup."""
from pathlib import Path
import numpy as np
import sys

print('# source s0 step E K D V radial M8 U0 U1 meanHU directTrLnA deltaLnA')
for key in ('base','fine','late'):
    u=np.loadtxt(Path(sys.argv[1])/(key+'.raw')).T
    offset=2400 if key=='late' else 0
    times=(640,1600) if not offset else range(2400,4800,160)
    for start in times:
        i=(start-offset)*4
        for thin in (1,2):
            x=u[:,i:i+641:thin]
            t,K,D,V,A,B,M,U=x[:8]
            assert t[-1]-t[0]==160 and t[0]+offset==start
            R=K+D+V
            H=6.335476420e-11*np.sqrt(R)
            def avg(y):return np.trapezoid(y,t)/160
            data=[avg(y) for y in [R,K,D,V,R-A-B,M]]
            data+=[U[0],U[-1],avg(H*U),np.trapezoid((-2*K+2*D+4*V)/R,x[-1]),x[-1,-1]-x[-1,0]]
            print(key,start,thin/4,*['%.13g'%v for v in data])
