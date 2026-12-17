"""Complex vacuum two-body form factors for the leading threshold interactions."""
import numpy as np
m=9059.32
def loops(t):
    t=np.asarray(t,dtype=float)
    assert np.all(t>=0)
    u=np.maximum(t,1.e-4)
    f=(np.arcsin(np.sqrt(np.minimum(u,1)))+1j*np.arccosh(np.sqrt(np.maximum(1,u))))**2
    S=np.where(t<1e-4,1+7*t/30+2*t**2/21,1.5*(u+(u-1)*f)/u**2)
    P=np.where(t<1e-4,1+t/3+8*t**2/45,f/u)
    B=np.where(t<1e-4,1+8*t/15+12*t**2/35,3*(f-u)/u**2)
    return S,P,B
def coefficients(q2,hybrid=True):
    """Inputs invariant q²/m². Outputs radial and angular coefficients, each Y,2,3 then input axes."""
    q2=np.asarray(q2,dtype=float)
    D,A,C=loops(q2*(m/200000)**2) # D, two U
    Q,_,_=loops(q2*(m/60000)**2)
    L,F,J=loops(q2*(m/2200)**2)
    b=np.stack([3*D+Q/3+L/2,3*Q+L/2,1.5*D+2*Q])*4/3
    if hybrid:b+=np.stack([C/3+J/2,J/2,C/2])*2/3
    d=(np.array([.36**2/(4*np.pi),.65**2/(4*np.pi),.073566])/(2*np.pi)).reshape((3,)+(1,)*q2.ndim)
    return -b*d,np.stack([2*A/3+F,F,A])*d
