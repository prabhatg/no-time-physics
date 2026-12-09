"""Prescribed static 1+1 background, independently prepared stationary and traveling probes."""
import math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

def configure(test):
    linear=test in ('T383','T384','G445','G446','G447')
    design=[(0,0,0),(.12,.09,.20),(.36,-.13,.80),(-.31,.14,.80),(.42,.21,.35),(-.22,-.11,.45)]
    return [dict(a=a,b=0. if linear else b,f=f,h=.62,L=1.1,D=8,K=3.2,Q=.18,T0=.2) for a,b,f in design]

def reading(test,c,measure=False):
    a,b,h,L,D,K,f,Q=(c[x] for x in ('a','b','h','L','D','K','f','Q'))
    N=lambda x:1+a*x+b*x*x
    grad=lambda x:a+2*b*x
    def flight(x,y):
        if not measure: return abs(quad(lambda z:1/N(z),x,y,epsabs=1e-12)[0])
        if x==y: return 0.
        sg=1 if y>x else -1
        def hit(t,s): return s[0]-y
        hit.terminal=True
        sol=solve_ivp(lambda t,s:[sg*N(s[0])],(0,20),[x],events=hit,rtol=1e-11,atol=1e-12,max_step=.14)
        if not sol.t_events[0].size: raise RuntimeError('beam missed endpoint')
        return sol.t_events[0][0]
    def ratio(x,y):
        return 2*(y-x)/(flight(x,y)+flight(y,x))
    def weight(x):
        if not measure: return grad(x)/N(x)
        # Local force per invariant mass from the energy to raise a probe by a small signed proper span.
        # Average two endpoint weighing procedures; compare using clock at x, not the remote clock.
        step=.0005
        return (N(x+step)-N(x-step))/(2*step*N(x))
    if test=='T383': return ratio(0,L)-1,0.
    if test=='T384': return ratio(-L/2,L/2)-ratio(-L/4,L/4),0.
    if test=='G445':
        # Match a stationary one-way optical target, then read the independently marked rail at return.
        length=brentq(lambda y:flight(0,y)-L,0,2.6,xtol=1e-12) if measure else (math.expm1(a*L)/a if a else L)
        return length,L
    if test=='G446': return weight(h),a
    if test=='G447':
        # Frame pulley sends signed force (weight plus radiation pressure) to transverse 4-spring bar.
        # Heat and circulating radiation carry equal total energy in the tray. Radiation presses a port.
        F=weight(h)+Q*f/3
        if measure:
            M=4*K*np.array([[2,-1,0,0],[-1,2,-1,0],[0,-1,2,-1],[0,0,-1,1]],float)
            return L+np.linalg.solve(M,[0,0,0,F])[-1],L+weight(h)/K
        return L+F/K,L+weight(h)/K
    if test=='T385':
        # Competing Rindler member matches N(0), N'(0); it predicts identical center acceleration.
        flinear=lambda x:math.log1p(a*x)/a if a else x
        return ratio(-L/2,L/2),L/(flinear(L/2)-flinear(-L/2))
    if test=='T386':
        # Two smooth closed paths: traveling atom vs reference atom at x=0. Carrier in radians.
        amp=h
        def factor(t,tidal):
            x=amp*math.sin(math.pi*t/D)**2
            v=amp*math.pi/D*math.sin(2*math.pi*t/D)
            return math.sqrt((1+a*x+tidal*x*x)**2-v*v)
        alt=quad(lambda t:factor(t,0.),0,D,epsabs=1e-12)[0]-D
        if measure:
            discrete=np.linspace(0,D,81)
            om=1.3
            s=solve_ivp(lambda t,s:-1j*om*factor(t,b)*s,(0,D),[1+0j],t_eval=discrete,rtol=1e-11,atol=1e-12)
            tau=-np.unwrap(np.angle(s.y[0]))[-1]/om
        else: tau=quad(lambda t:factor(t,b),0,D,epsabs=1e-12)[0]
        return tau-D,alt
    if test=='T387':
        # Opposite dwell orders around a transverse pi/2 pulse; an ideal phase link carries a qubit
        # between benches and cancels transport phase. Both arms receive the same total proper time.
        p=.9*N(0); q=.9*N(h)
        def y(i,j):
            if not measure: return math.cos(i)*math.sin(j)
            U=lambda t:np.diag(np.exp(np.array([-.5j,.5j])*t))
            X=(np.eye(2)-1j*np.array([[0,1],[1,0]]))/math.sqrt(2)
            z=U(j)@X@U(i)@(np.ones(2)/math.sqrt(2))
            return 2*(z[0].conjugate()*z[1]).imag
        return y(p,q)-y(q,p),0.
    if test=='G448':
        # Independent optical adjustment gives two mirror positions on a marked rail at equal one-way delays.
        if measure:
            right=brentq(lambda z:flight(0,z)-.75,0,1.8,xtol=1e-12)
            left=brentq(lambda z:flight(z,0)-.75,-1.7,0,xtol=1e-12)
        else:
            # Invert optical coordinate by Riccati flow dx/du=1+a*x+b*x² using a 2x2 linear generator.
            from scipy.linalg import expm
            H=np.array([[a,1],[-b,0]])
            def inv(u):
                z=expm(u*H)@np.array([0,1])
                return z[0]/z[1]
            left,right=inv(-.75),inv(.75)
        alt=(2*math.sinh(.75*a)/a if a else 1.5)
        return right-left,alt
    # Curvature estimator from local weighings at three spaced rail marks. Without acceleration²
    # correction the gradient of support acceleration gives a false tide even for a Rindler frame.
    delta=.002
    if measure: acceleration_gradient=(weight(h+delta)-weight(h-delta))/(2*delta)
    else: acceleration_gradient=(grad(h+delta)/N(h+delta)-grad(h-delta)/N(h-delta))/(2*delta)
    if measure: value=acceleration_gradient+weight(h)**2
    else: value=2*b/N(h)
    return value,acceleration_gradient
