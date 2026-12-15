"""Independent interval reconstruction of radar geometry and support."""
import numpy as np
from flint import arb,ctx
from shared import get
ctx.prec=96
ell=arb(29)/100
beta=arb(1)/arb(2).sqrt()
forward=ell/(1-beta)
back=ell/(1+beta)
assert (forward+back-4*ell).contains(0)
def read(z,velocity,duration):
    t=duration/2
    x=velocity*t
    assert t+abs(x)<1
    def score(row):
        tim,*space=[arb(int(a))/10**7 for a in row]
        space0=space[0]
        tail=sum(y*y for y in space[1:])
        for s in (-1,1):
            dtime=t+s*(tim-1)
            margin=dtime-((x+s*space0)**2+tail).sqrt()
            assert margin<0 or margin>0
            if margin<0:return 0
        return 1
    return sum(map(score,z))
with open('ruler.log') as f:
    for line in f:
        d,n,x,y,z,a,b=line.split()
        p,_=get(int(d),int(n),0)
        points=np.rint(p*10**7).astype('int64')
        D=forward+back
        assert read(points,0,D)==int(x)
        assert read(points,beta,D)==int(y)
        assert read(points,0,2*ell)==int(z)
        for i,j,key in [(x,y,a),(y,z,b)]:
            if i=='0' or j=='0':
                assert key=='empty'
                continue
            ratio=(arb(i)/arb(j)).root(int(d))/arb(2).sqrt()
            assert abs(ratio-1)<arb('.1') if key=='pass' else abs(ratio-1)>arb('.1')
print('Radar benchmark independently enclosed')
