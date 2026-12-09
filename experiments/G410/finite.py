"""A constant force for a finite, externally timed interval. Relative phase cancels free ground evolution."""
import cmath
import math
from functools import lru_cache
from impulse import calibration

def calc(c,midpoint=False):
    k,h=calibration()
    om,mass,q=c['omega'],c['mass'],c['charge']
    a=0j
    phase=0.
    out=[]
    for level,dt in c['word']:
        # Pin each drive by force-time integral k*q*level; level=0 gives a coast segment.
        f=k*q*level/dt
        theta=om*dt
        b=f/math.sqrt(2*h*mass*om)/om
        R=cmath.exp(-1j*theta)
        if midpoint:
            # A sudden impulse at the midpoint agrees to leading order for a short pulse.
            z=1j*k*q*level/math.sqrt(2*h*mass*om)*cmath.exp(-.5j*theta)
            internal=0.
        else:
            z=b*(1-R)
            internal=b*b*(theta-math.sin(theta))
        phase+=internal+(z*(a*R).conjugate()).imag
        a=a*R+z
        ov=cmath.exp(-.5*abs(a)**2+1j*phase)
        out.append(dict(spin_x=ov.real,spin_y=ov.imag,phase=phase,
                        position=math.sqrt(2*h/(mass*om))*a.real,
                        recoil=math.sqrt(2*h*mass*om)*a.imag,
                        work=h*om*abs(a)**2))
    return out

@lru_cache(None)
def ops(cut):
    import numpy as np
    from scipy.sparse import diags
    a=diags(np.sqrt(np.arange(1,cut)),1,shape=(cut,cut),format="csr")
    n=diags(np.arange(cut),0,format="csr")
    return a,n

def evaluate(c,cut):
    import numpy as np
    from scipy.sparse.linalg import expm_multiply
    h,k=.9,.8
    om,mass,q=c['omega'],c['mass'],c['charge']
    a,n=ops(cut)
    st=np.zeros(cut,complex); st[0]=1
    out=[]
    pos=(a.T+a)*math.sqrt(h/(2*mass*om))
    mom=(a.T-a)*(1j*math.sqrt(h*mass*om/2))
    previous_x=0.
    integrated_work=0.
    for level,dt in c['word']:
        H=h*om*n-k*q*level/dt*pos
        mat=(-1j*dt/h)*H
        st=expm_multiply(mat,st,traceA=mat.diagonal().sum())
        x=float(np.vdot(st,pos@st).real)
        dwork=k*q*level/dt*(x-previous_x)
        integrated_work+=dwork
        previous_x=x
        out.append(dict(spin_x=float(st[0].real),spin_y=float(st[0].imag),
                      force_work_step=dwork,integrated_force_work=integrated_work,
                      position=x,recoil=float(np.vdot(st,mom@st).real),
                      work=float(np.vdot(st,h*om*n@st).real),norm=float(np.vdot(st,st).real),
                      boundary_population=float(abs(st[-1])**2)))
    return out

def policies(c,port):
    full=calc(c)
    approx=calc(c,True)
    return full[-1][port],approx[-1][port],full
