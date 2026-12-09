"""Displace between a squeeze pulse and its inverse; accumulate Ramsey phase and motional work."""
import math
import cmath
from functools import lru_cache
from impulse import calibration

def calc(c,scalar=False):
    k,h=calibration()
    m,w,q=c['mass'],c['omega'],c['charge']
    a=0j
    phase=0.
    out=[]
    for u,v,r,t in c['word']:
        d=k*q*complex(u,v)/math.sqrt(2*h*m*w)
        # The scalar substitute agrees on the amplified-axis calibration at theta=0, v=0.
        z=d*math.exp(r) if scalar else d*math.cosh(r)+cmath.exp(1j*t)*d.conjugate()*math.sinh(r)
        phase+=(z*a.conjugate()).imag
        a+=z
        ov=cmath.exp(1j*phase-.5*abs(a)**2)
        out.append(dict(spin_x=ov.real,spin_y=ov.imag,position=math.sqrt(2*h/(m*w))*a.real,
                        recoil=math.sqrt(2*h*m*w)*a.imag,work=h*w*abs(a)**2,phase=phase))
    return out

@lru_cache(None)
def ops(cut):
    import numpy as np
    from scipy.sparse import diags
    a=diags(np.sqrt(np.arange(1,cut)),1,shape=(cut,cut),format="csr")
    return a,a@a

def evaluate(c,cut):
    import numpy as np
    from scipy.sparse.linalg import expm_multiply
    h,k=.9,.8
    m,w,q=c['mass'],c['omega'],c['charge']
    a,a2=ops(cut)
    st=np.zeros(cut,complex)
    st[0]=1.
    out=[]
    for u,v,r,t in c['word']:
        d=k*q*complex(u,v)/math.sqrt(2*h*m*w)
        gen=.5*r*(cmath.exp(-1j*t)*a2-cmath.exp(1j*t)*a2.T)
        if r:
            st=expm_multiply(gen,st,traceA=0)
        if d:
            st=expm_multiply(d*a.T-d.conjugate()*a,st,traceA=0)
        if r:
            st=expm_multiply(-gen,st,traceA=0)
        # A held-out material can split n>=2 levels without changing vacuum or the
        # one-quantum transition. This supplied contact exposure is invisible to one-line calibration.
        if c.get('kerr',0):
            n=np.arange(cut)
            st*=np.exp(-.5j*c['kerr']*n*(n-1))
        amp=np.vdot(st,a@st)
        out.append(dict(spin_x=float(st[0].real),spin_y=float(st[0].imag),
             position=math.sqrt(2*h/(m*w))*amp.real,recoil=math.sqrt(2*h*m*w)*amp.imag,
             work=h*w*float(np.arange(cut)@abs(st)**2),norm=float(np.vdot(st,st).real),
             boundary_population=float(abs(st[-1])**2)))
    return out

def policies(c,port):
    full=calc(c)
    other=calc(c,True)
    return full[-1][port],other[-1][port],full
