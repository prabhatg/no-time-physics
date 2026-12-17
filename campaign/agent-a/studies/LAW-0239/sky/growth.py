"""Linear dust dynamics, σ_i fixed and z_i the initial momentum/kJ."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jv,yv,jvp,yvp
from math import exp,sqrt,log

def asymptote(z):
    # Limiting ODE in u=sqrt(3/2)*z exp(-N), Φ_NN+2.5Φ_N+u²Φ=0
    def basis(u):
        n=1.25
        return u**n*np.array([[jv(n,u),yv(n,u)],[-u*jvp(n,u)-n*jv(n,u),-u*yvp(n,u)-n*yv(n,u)]])
    u=sqrt(1.5)*z
    return (basis(u/10)@np.linalg.solve(basis(u),[1.,0.]))[0]

def mode(si,zi,eps):
    def perturb(N,data):
        x,phi,dphi=data
        s=si*exp(x)
        w=s/(2+7*s)
        c=s/(1+7*s)
        z=zi*exp(-N)
        force=1.5*z*z/((1+7*s)*(1+3.5*s))
        return [-3*(1+4*s)/(1+7*s),dphi,-(2.5+3*c-1.5*w)*dphi-(force+3*(c-w))*phi]
    def psi(s,z,phi,dphi):
        return phi-(z*z*phi+2*s*(1+3.5*s)*(phi+dphi))/((1+4*s)*(1+7*s))
    res=solve_ivp(perturb,(0.,log(10)),[0.,1.,0.],method='DOP853',atol=eps*.1,rtol=eps)
    assert res.success
    x,ph,dph=res.y[:,-1]
    sf=si*exp(x)
    af=10*((1+4*sf)/(1+4*si))**.25
    assert abs(exp(x)*af**3-1)<1e-7
    return np.array([psi(si,zi,1,0),af,ph,psi(sf,zi/10,ph,dph)])
print('s_i z_i initial force potential, final visible scale ratio, final lensing potential, final force potential, vanishing s_i lensing limit')
for si in [1.e-6,1.e-8]:
    for zi in [.1,1,2,10]:
        p=mode(si,zi,1.e-10)
        q=mode(si,zi,1.e-13)
        assert max(abs(p-q))<1.e-7
        a=asymptote(zi)
        print(' '.join('%.10g'%x for x in [si,zi,*q,a]))
        if si==1.e-8:assert abs(q[2]-a)<1.e-5
        if zi>1:assert q[0]<0
        if zi<1:assert q[0]>0
