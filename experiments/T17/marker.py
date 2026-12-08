"""X-dressed encounter bond. Separate local reader and signed-B scorer."""
from dataclasses import dataclass
import numpy as np
from scipy.linalg.lapack import dtrsyl
from graph import Receiver, decompose, PHASE, KAPPA, N

FEATURES=('F','Q_A','p_A','p0','dW','dQ_A','dp_A','dp0')


@dataclass
class Marked:
    plus: np.ndarray
    minus: np.ndarray
    cross: np.ndarray
    dark_plus: float
    dark_minus: float


def route_model(upper, lower, weights):
    model=Receiver(upper,lower)
    positive=np.asarray(weights,dtype=float)
    negative=positive.copy(); negative[0]*=-1
    sectors=[]
    for w in (positive,negative):
        t,z,_=decompose(model.generator(w))
        dark=0. if z.shape[1]==N else max(0.,1.-z[0]@z[0])
        sectors.append((t,z,dark))

    def gram(i,j):
        ti,zi,_=sectors[i]; tj,zj,_=sectors[j]
        rhs=-np.outer(zi[0],zj[0])
        y,scale,code=dtrsyl(ti,tj,rhs,tranb='T')
        if code or scale<1e-250:
            raise ArithmeticError("Unresolved sector Sylvester equation.")
        cov=(zi@y@zj.T)/scale
        return (cov+cov.T)/2 if i==j else cov
    return Marked(gram(0,0),gram(1,1),gram(0,1),sectors[0][2],sectors[1][2])


def blocks(model,enabled=True):
    """Real site/internal covariances for the two Z register results."""
    if not enabled:
        return model.plus,np.zeros_like(model.plus)
    same=model.plus+model.minus
    mix=model.cross+model.cross.T
    return (same+mix)/4,(same-mix)/4


def local_raw(cov,start=10,stop=40):
    s=np.arange(3*start,3*stop,3)
    mass=KAPPA*np.trace(cov[3*start:3*stop,3*start:3*stop])
    # This reader explicitly indexes A/S coherence and populations only.
    coh=PHASE[s+1]*PHASE[s].conj()*cov[s+1,s]
    return np.array([mass,-2*KAPPA*coh.imag.sum(),KAPPA*cov[s+1,s+1].sum(),KAPPA*cov[s+2,s+2].sum()])


def read_local(model,enabled=True):
    c0,c1=blocks(model,enabled)
    u,v=local_raw(c0),local_raw(c1)
    f=u[0]+v[0]
    values=np.r_[f,(u+v)[1:]/f,(v-u)/f]
    return dict(zip(FEATURES,values))


def read_B(model,enabled=True):
    c0,c1=blocks(model,enabled)
    s=np.arange(30,N,3)
    cov=c0+c1
    coh=PHASE[s+2]*PHASE[s].conj()*cov[s+2,s]
    return -2*KAPPA*coh.imag.sum()/local_raw(cov)[0]


def full_blocks(model,enabled=True):
    """Score-only projector for every material matrix entry."""
    result={}
    for bit,cov in enumerate(blocks(model,enabled)):
        for channel,start,stop in [('near',8,10),('far',10,40)]:
            d=np.zeros((3,3),complex)
            for n in range(start,stop):
                sl=slice(3*n,3*n+3)
                d+=KAPPA*PHASE[sl,None]*cov[sl,sl]*PHASE[sl].conj()
            result[channel,bit]=d
    return result
