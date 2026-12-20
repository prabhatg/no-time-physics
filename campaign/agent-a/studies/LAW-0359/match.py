"""Exploratory repair with pump loading and resolution independently varied."""
from bubble import response,pump,pbase
from predict import intervals
from scipy.special import roots_legendre
import numpy as np
def compute(factor,strength,w,offset,n):
    gain=strength/.04
    bare,D,R,cuts,rates=response(factor,128,gain)
    node,mass=roots_legendre(n)
    F=mass@np.array([rates(4+offset+x*w) for x in node])/2
    p,l,m=F[2:]
    assert abs(F[1]/p-.5-(m-l)/(2*p))<1e-10
    return np.r_[F[1]/p,p,l,m]
for label,g,w,offset in [('broad',.04,.08,.0004),('widthOnly',.04,5.4e-6,0),
                        ('matched',2.7e-6,5.4e-6,0),('detune1',2.7e-6,5.4e-6,5.4e-6),
                        ('detune10',2.7e-6,5.4e-6,54e-6),('wide',2.7e-6,54e-6,0)]:
    for scale in (1,2):
        B,p,l,m=compute(scale,g,w,offset,256)
        assert max(abs(np.array([B,p,l,m])-compute(scale,g,w,offset,512)))<1e-8
        limits=intervals(p,l,m) if p>.00506 else (0,1,0,1)
        print(label, scale,'B dP dL dM reciprocal general',*('%.9f'%x for x in [B,p,l,m,*limits]))
print('matched relative energy half-width',5.4e-6/8,'inverse energy half-width',4/5.4e-6)
