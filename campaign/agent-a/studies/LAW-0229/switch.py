"""Two spacelike vertices in the local impulse model. All dimensions as in recoil."""
import itertools
from fractions import Fraction as F
from math import log,exp
offset=F(1,1000)
def sq(r):return r[0]**2+r[1]**2
def ledger(paths):
    return tuple(sum(v) for v in zip(*[(e,e*vx,e*vy,e*sq((vx,vy))/2,e*sq((x,y)),e*x,e*y,
                                        e*(x*x-y*y),e*2*x*y) for e,x,y,vx,vy in paths]))
def bank(origin,bit):
    # Two opposite pairs per orthogonal incoming axis, equal position weights.
    # Keep all paths separately, including those coincident on the projected cut.
    for i in range(8):
        sign=(-1)**i
        axis=i//4 if bit is None else bit
        dx,dy=(sign,0) if axis==0 else (0,sign)
        v=F(1,100)
        yield F(1,4),origin+dx,dy,v*dx,v*dy
def phase(paths):
    return sum(float(e)/2*log(abs((4+complex(x,y)**2)/(4-complex(x,y)**2))) for e,x,y,_,_ in paths)
def paths(a,b):return list(bank(offset,a))+list(bank(-offset,b))
print('settings P+ Px Py P- I Dx Dy ReM2 ImM2 differential')
for a,b in [(None,None),*itertools.product(range(2),repeat=2)]:
    v=paths(a,b);r=ledger(v)
    assert r[:7]==(4,0,0,F(1,5000),4+4*offset**2,0,0)
    assert r[4]<F('4.004') and max(sq((x,y)) for _,x,y,_,_ in v)<F('2.25')
    print(a,b,*[float(x) for x in r],'%.12g'%phase(v))
    if a is not None and a==b:assert abs(phase(v))>.978533
print('probability bound for fewer than 10000 XX in 50000 attempts',exp(-12500*.2**2/2))
