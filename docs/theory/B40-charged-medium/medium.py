"""Physical reference model for calibration and held meter. No forecast imports."""
import json
import numpy as np
from scipy.integrate import solve_ivp

def setup():
    return json.load(open('medium.json'))

def static_charge(k,w2,beta):
    # Static charge source amplitude = +1. Unknowns are field and induced charge.
    # Gauss: -k E - rho = +1. Zero current acceleration: w2 E - beta^2 k rho = 0.
    E,rho=np.linalg.solve([[-k,-1.],[w2,-beta**2*k]],[1.,0.])
    return -rho

def ringdown(k,w2,beta,mode,rtol):
    # Fourier-amplitude equations on a periodic homogeneous 3D medium.
    # L state is [E_cos,J_cos,rho_sin]; T state is [E_cos,J_cos,B_sin].
    if mode=='density' and k==0:raise ValueError('Uniform density is neutral; calibrate with E and J')
    if mode=='density':
        mat=np.array([[0,-1,0],[w2,0,-beta**2*k],[0,k,0.]])
        state=[1.,0.,-k]
        def zero(t,y):return -y[2]/k
        def energy(y):return .5*(y[0]**2+(y[1]**2+beta**2*y[2]**2)/w2)
    else:
        mat=np.array([[0,-1,-k],[w2,0,0],[k,0,0.]])
        state=[1.,0.,0.]
        def zero(t,y):return y[0]
        def energy(y):return .5*(y[0]**2+y[1]**2/w2+y[2]**2)
    zero.direction=-1;zero.terminal=False
    # Fixed readout horizon, plus independently integrated negative-going first zero.
    ts=np.arange(0,4.0001,.125)
    sol=solve_ivp(lambda t,y:mat@y,(0.,4.),state,rtol=rtol,atol=rtol/100,
                  events=zero,t_eval=ts,method='DOP853',max_step=.25)
    assert sol.success and len(sol.t_events[0])>=1
    E=energy(sol.y);drift=np.max(np.abs(E-E[0]))/E[0]
    gauss=np.max(np.abs(sol.y[2]+k*sol.y[0])) if mode=='density' else 0.
    return sol.t_events[0][0],drift,gauss,zip(sol.t,sol.y.T)
