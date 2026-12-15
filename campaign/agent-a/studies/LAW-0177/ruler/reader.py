"""Input contains candidate dimension from infer.py and neutral order counts."""
import numpy as np
import json,sys
from math import gamma,pi

def read(item):
    d,N,A,B,C=item
    if d is None:
        return [None]*4
    unit=pi**((d-1)/2)/gamma((d+1)/2)/(d*2**(d-1))
    T=(N/unit)**(1/d)
    K,L,R=[(np.asarray(x)/unit)**(2/d) for x in [A,B,C]]
    H=np.eye(len(K))-1/len(K)
    u,s,v=np.linalg.svd(-H@K@H/2)
    if s[d-1]<=0 or s[d-1]<.10*s[0] or s[d]>.50*s[d-1]:
        return [T,None,None,None]
    a=-H@(L[:,::2]-L[:,1::2])/2
    b=-H@(R[::2]-R[1::2]).T/2
    D=np.diag(b.T@((v[:d].T/s[:d])@u[:,:d].T)@a)
    return [T]+[float(np.sqrt(-x)) if x<0 else None for x in D]

for line in sys.stdin:
    print(json.dumps(read(json.loads(line))))
