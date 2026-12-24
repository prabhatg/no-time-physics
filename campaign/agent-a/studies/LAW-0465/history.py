"""Slow expansion histories. kappa is comoving k/mu, a_s=1. Peak per input amplitude."""
from radial import *
from scipy.optimize import minimize_scalar
from scipy.special import airy
from scipy.integrate import solve_ivp
xs=2/3
ns=state(xs)[3]
def N(x):return state(x)[3]/ns
def gain(kappa,end,p):
    # Entire positive support bracketed by roots of the comoving band edge.
    def test(x):return state(x)[1]-kappa*kappa*N(x)**(2/3)
    peak=minimize_scalar(lambda x:-test(x),bounds=(.0001,xs),method='bounded').x
    if test(peak)<=0:return 0.
    lo=max(end,brentq(test,1e-13,peak))
    hi=brentq(test,peak,xs)
    if hi<=lo:return 0.
    def integrand(x):
        W,B,D,n,h=state(x)
        return growth(x,kappa*(n/ns)**(1/3))*D/(12*x*W*(n/ns)**p)
    return quad(integrand,lo,hi,epsabs=1e-10,limit=100)[0]
def sweep(end,p):
    opt=minimize_scalar(lambda k:-gain(k,end,p),bounds=(.02,1.02),method='bounded',options={'xatol':1.e-8})
    k=opt.x
    return k,-opt.fun,ns*(2*pi/k)**3
def amp(r,Y):
    b=(2.4*Y**2*r**2)**(1/3)
    t0=-b*r*r/8
    u,v,j,l=airy(t0)
    w,m,z,h=airy(t0+b)
    slope=-1j*sqrt(.3)*Y*r*r/b
    return abs(pi*((l-slope*j)*w+(slope*u-v)*z))
def best(Y):
    grid=np.linspace(.05,2.81,300)
    k=amp(grid,Y).argmax()
    o=minimize_scalar(lambda r:-amp(r,Y),bounds=(grid[k-1],grid[k+1]),method='bounded',options={'xatol':1e-9})
    return -o.fun,o.x
if __name__=='__main__':
    for end in [xc,1/3,0]:
        for p in [2/3,.5,0]:
            k,g,Q=sweep(end,p)
            out('end p k_com gain_coefficient charge',end,p,k,g,Q)
    for L in [1.e3,1.e5,1.e8]:
        Y=brentq(lambda Y:best(Y)[0]-L,3,25)
        a,r=best(Y)
        sol=solve_ivp(lambda t,z:[z[1],.3*Y**2*r*r*(8*t-r*r)*z[0]],(0,1),
            [1+0j,-1j*sqrt(.3)*Y*r*r],method='DOP853',rtol=1e-11,atol=1e-12)
        assert sol.success and abs(abs(sol.y[0,-1])/a-1)<1e-8
        out('target gain Y r k/k_inst',L,Y,r,r/2)
