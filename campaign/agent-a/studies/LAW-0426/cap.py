"""Peak population extension. Quadrature of the lower bound and an independent
real rotation integrator for the arc, boundary, arc construction."""
import numpy as np
from numpy import sqrt,sin,cos,pi
from scipy.integrate import quad,solve_ivp

def cap(kind,r):
    a=pi/(2 if kind=='record' else 4)
    R=min(r,1-(1-a/pi)**2)
    m=sqrt((1-R)/R)
    return (pi*sqrt(1+m*m)-m*(pi-a))/(2 if kind=='record' else 1)

def check(kind,r):
    a=pi/(2 if kind=='record' else 4)
    R=min(r,1-(1-a/pi)**2)
    m=sqrt((1-R)/R)
    u=np.arcsin(sqrt(R))
    rad=quad(lambda z:sqrt(max(0,1-(m*np.tan(z))**2)),0,u,epsabs=1e-12,epsrel=1e-12)[0]
    mult=2 if kind=='record' else 1
    assert abs((2*rad+m*a)/mult-cap(kind,r))<1e-10
    half=pi*sqrt(R)/2
    flat=max(0.,(a-pi*(1-sqrt(1-R)))*m)
    # Start at polar angle zero. Travel clockwise to -a, or -a/2.
    y=np.array([1.,0.,0.])
    peak=0.
    elapsed=0.
    spans=[(half,m),(flat/mult,-1/m)]+([(half,m)] if mult==1 else [])
    angle=0.
    for span,rate in spans:
        if span<1e-14:continue
        def ode(t,z):
            th=angle+t*rate
            direction=np.array([cos(th),sin(th)])
            return np.r_[-z[2]*direction,z[:2]@direction]
        sol=solve_ivp(ode,(0.,span),y,method='DOP853',rtol=3e-13,atol=3e-15,
                      t_eval=np.linspace(0.,span,201))
        assert sol.success
        y=sol.y[:,-1]
        peak=max(peak,max(sol.y[2]**2))
        elapsed+=span
        angle+=rate*span
    assert abs(elapsed-cap(kind,r))<1e-11 and abs(peak-R)<1e-9
    assert abs(y[0]-sqrt(1-y[2]**2)*cos(a/mult))<1e-9
    assert abs(y[1]+sqrt(1-y[2]**2)*sin(a/mult))<1e-9
    if mult==1:assert abs(y[2])<1e-9
    print(kind,'cap peak action endpoint_Q %.6f %.6f %.10f %.6f'%(r,peak,elapsed,y[2]**2))
if __name__=='__main__':
    for kind in ['record','return']:
        for r in [1.,.75,.4375,.25,.1,.01,.001]:check(kind,r)
