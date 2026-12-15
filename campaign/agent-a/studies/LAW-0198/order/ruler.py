"""Integer arithmetic in Z[sqrt(2)]. Coordinates of synthetic endpoints."""
from shared import get
import numpy as np
D=10**7
def positive(a,b):
    # a+b*sqrt(2) > 0
    if b>=0:return a>0 or a*a<2*b*b
    return a>0 and a*a>2*b*b
def inside(z,t,moving):
    # endpoints at +/- t/2 relative to t=1, x=+/- t*sqrt(2)/4
    u,*v=map(int,z)
    c=t//4 if moving else 0
    for s in [-1,1]:
        dt=t//2-s*(u-D)
        if dt<=0 or not positive(dt**2-sum(x*x for x in v)-2*c*c,2*s*c*v[0]):
            return False
    return True
def gate(a,b,d):
    if not a or not b:return 'empty'
    return 'pass' if b*9**d*2**(d//2)<=a*10**d<=b*11**d*2**(d//2) else 'fail'
for d in [2,4]:
    for n in (128,256,512,1024):
        p,_=get(d,n,0)
        z=np.rint(p*D).astype(int)
        a,b,c=[sum(inside(x,t,m) for x in z) for t,m in ((11600000,0),(11600000,1),(5800000,0))]
        print(d,n,a,b,c,gate(a,b,d),gate(b,c,d))
