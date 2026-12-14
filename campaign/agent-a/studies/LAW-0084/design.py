"""Public deterministic artificial fixtures. Angles are radians."""
from math import pi
def devices():
    for o in (-1,1):
        for alpha,chi in [(0.,0.),(.04,-.03),(.61,-.44),(1.53,1.55)]:
            for mode,p,phi,theta,lam in [
              ('fresh',1,0,0,1),('return',1,0,0,1),('slip',1,o*.57,0,1),
              ('twist+',1,0,o*.53,1),('twist-',1,0,-o*.53,1),
              ('partial',.64,o*.27,o*.43,.97),('dephase',1,-o*.37,0,.65),
              ('flat',0,0,0,1),('outside',1,0,0,.71)]:
                yield [mode,o,alpha,chi,p,phi,theta,lam]
