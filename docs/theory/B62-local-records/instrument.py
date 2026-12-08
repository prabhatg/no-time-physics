import cmath
import math
import numpy as np
from scipy.linalg import expm

def triangular(x):
    return 1-x*x/2 if x<=1 else (2-x)**2/2

def observations(events,mirror,delta,held=False):
    reports=sorted((t+(delta if kind=='heat' else 0.),kind,e) for t,kind,e in events)
    rotor=0.
    spin=np.array([1.,0.,0.])
    state=np.array([1,1],dtype=complex)/math.sqrt(2)
    x=v=last=store=heat=sample=0.
    # The first and third laser positions are respectively 0 and the final state.
    for t,kind,e in sorted([(t,k,n) for t,k,n in reports if 0<=t<2]+[(1.,'laser',0.),(2.,'laser',0.)]):
        dt=t-last
        om=np.array([1.7*store,2.3*heat,1.11])
        if held:
            h=np.array([[om[2],om[0]-1j*om[1]],[om[0]+1j*om[1],-om[2]]])/2
            state=expm(-1j*dt*h)@state
            g=.70*store+1.35*heat
            x+=v*dt+g*dt*dt/2
            v+=g*dt
        else:
            u=om/np.linalg.norm(om)
            th=dt*np.linalg.norm(om)
            spin=spin*math.cos(th)+np.cross(u,spin)*math.sin(th)+u*np.dot(u,spin)*(1-math.cos(th))
        rotor+=dt*(1.27+2.7*store+1.9*heat)
        if kind=='laser' and t==1:sample=x
        elif kind=='heat': heat+=e
        elif kind=='stored': store+=e
        last=t
    if held:
        phase=2.4*(x-2*sample)+mirror
        a,b=state
        transverse=2*a.conjugate()*b
        longitudinal=abs(a)**2-abs(b)**2
        # Independent integral of field level by signed reports for the scalar oscillator.
        total=2*1.27+sum((2-t)*e*(1.9 if kind=='heat' else 2.7) for t,kind,e in reports if 0<=t<2)
    else:
        phase=2.4*sum(e*(1.35 if kind=='heat' else .7)*triangular(t) for t,kind,e in reports if 0<=t<2)+mirror
        transverse=spin[0]+1j*spin[1]
        longitudinal=spin[2]
        total=rotor
    return [cmath.exp(1j*total),transverse,complex(longitudinal),cmath.exp(1j*phase)]
