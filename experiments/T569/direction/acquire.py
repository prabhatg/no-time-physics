from math import asinh,cosh,exp,log,sinh,sqrt
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq

def reading(config,half):
    bench=config['apparatus']
    m=bench['omega_m']
    if m is None:
        a=lambda t:1+t
        H=lambda t:1/(1+t)
        ts=lambda z:1/(1+z)-1
    else:
        h=sqrt(1-m); s=sqrt((1-m)/m); u=asinh(s)
        a=lambda t:(sinh(u+1.5*h*t)/s)**(2/3)
        H=lambda t:sqrt(m/a(t)**3+1-m)
        ts=lambda z:(asinh(s*(1+z)**(-1.5))-u)/(1.5*h)
    emission=ts(config['z'])
    optical=lambda t1,t2:quad(lambda t:1/a(t),t1,t2,epsabs=1e-13)[0]
    chi=optical(emission,0)
    def derivative(tau,values):
        t,x,eta=values
        return [cosh(eta),sinh(eta)/a(t),bench['A']-H(t)*sinh(eta)]
    states=[]
    for tau in (-half,half):
        t,x,eta=solve_ivp(derivative,[0,tau],[0.,0.,0.],rtol=2e-12,atol=1e-16).y[:,-1]
        logline={}
        for direction in [1]+config['beams']:
            span=abs(direction*chi-x)
            root=brentq(lambda te:optical(te,t)-span,emission-.02,emission+.02,xtol=5e-15)
            logline[str(direction)]=log(a(t)/a(root))-direction*eta
        states.append(dict(tau=tau,log_one_plus_z=logline,
                           signed_proof_displacement=float(a(t)*x) if config['local_reader'] else None))
    def drift(direction):
        return (states[1]['log_one_plus_z'][str(direction)]-states[0]['log_one_plus_z'][str(direction)])/(2*half)
    local=sum(row['signed_proof_displacement'] for row in states)/half**2 if config['local_reader'] else None
    return dict(half=half,emissions=states,forward=drift(1),antipode=drift(-1) if config['beams'] else None,acceleration=local)
