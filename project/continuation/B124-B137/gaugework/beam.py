"""Model of an externally controlled two-state flavor analogue with two momentum packets."""
from itertools import product
from math import cos,sin
import numpy as np
from scipy.linalg import expm
I=np.eye(2)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
def readbeam(kind,ports,dw,mode,full=False):
    # Coherent +x input in mass basis, identical for both populations.
    # A spin flip is a deliberately imposed analogue operation.
    vals=[]; signwords=[]
    branch=((-1,1) if mode=='fixed' else None)
    if mode=='renewed': choices=product((-1,1),repeat=len(ports))
    else: choices=[(s,)*len(ports) for s in (-1,1)] if branch else [(0,)*len(ports)]
    choices=list(choices)
    for signs in choices:
        rho=.5*(I+X); v=np.array([1.,0.,0.])
        for (t,x,z,flip),s in zip(ports,signs):
            # dw sets a symmetric split in inverse beam energy.
            ax=np.array([x,0.,z+1.05+s*dw])
            if full:
                u=expm(-.5j*t*(ax[0]*X+ax[2]*Z))
                rho=u@rho@u.conj().T
                if mode=='markov':
                    rate=-np.log(cos(dw))
                    rho=.5*((1+np.exp(-rate*t))*rho+(1-np.exp(-rate*t))*(Z@rho@Z))
                if flip: rho=X@rho@X
            else:
                angle=np.linalg.norm(ax)*t; nh=ax/np.linalg.norm(ax)
                v=v*cos(angle)+np.cross(nh,v)*sin(angle)+nh*(nh@v)*(1-cos(angle))
                if mode=='markov': v[:2]*=cos(dw)**t
                if flip: v[1:]*=-1
        if full:
            vx=np.trace(rho@X).real; vy=np.trace(rho@Y).real; vz=np.trace(rho@Z).real
        else: vx,vy,vz=v
        a=1 if kind!='tag' else (.94 if signs[0]>0 else .41 if signs[0]<0 else .675)
        if kind=='material': obs=.5*(1+vz)
        elif kind=='tag': obs=vy
        else: obs=vx
        vals.append((a,obs)); signwords.append(''.join('+' if s>0 else '-' if s<0 else '0' for s in signs))
    denom=sum(a for a,_ in vals)/len(vals)
    return sum(a*r for a,r in vals)/len(vals)/denom,denom

def cases(kind):
    import json
    from pathlib import Path
    stress=json.loads(Path('selection.json').read_text())['strong']
    if kind=='echo':
        yield 'asymmetric_return' if stress else 'extended_echo',[(.85 if stress else 1.7,0,0,1),(1.42 if stress else 1.7,0,0,0)],.72 if stress else .86
    if kind=='tag': yield 'new_tag',[(1.77 if stress else 2.86,0,0,0)],.63 if stress else .82
    # A flip takes place immediately after the pulse whose flag equals 1.
    if kind=='echo':
        for nm,p in [('cal',[(1.,0,0,0)]),('balanced',[(1.,0,0,1),(1.,0,0,0)]),
            ('unequal',[(1.35,0,0,1),(.65,0,0,0)]),
            ('three',[(.8,0,0,1),(1.1,0,0,1),(.3,0,0,0)])]: yield nm,p,.72
    if kind=='revival':
        # Reuse one-duration calibration; commit different free exposures.
        for t in (1.,1.5,2.5,3.5,4.5,6.,8.):
            yield f't{t:g}',[(t,0,0,0)],.72
    if kind=='tag':
        for t in (0.,.55,1.4,2.4,3.6):
            yield f't{t:g}',[(t,0,0,0)],.57
    if kind=='material':
        for n,p in [('cal',[(1.,0,0,0)]),('cross',[(.8,.7,.25,0),(1.3,-.4,.65,0)]),
             ('flip',[(1.1,.75,.12,1),(.9,.75,.12,0)]),
             ('reverse',[(1.3,-.4,.65,0),(.8,.7,.25,0)]),
             ('triple',[(.8,.6,-.7,0),(1.4,-.85,.55,1),(.6,.9,-.3,0)])]: yield n,p,.72
