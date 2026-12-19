"""Linearized single-species post-score gravitational transport diagnostic."""
from halo import *
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
def E2(a):return .315/a**3+.000092/a**4+.684908
def dust(x,Y):
    a=np.exp(x)
    d=(-3*.315/a**3-4*.000092/a**4)/(2*E2(a))
    return [Y[1],1.5*.315/a**3/E2(a)*Y[0]-(2+d)*Y[1]]
def response(N):
    x=np.linspace(np.log(float(ai)),np.log(1/6),N+1)
    a=np.exp(x);E=np.sqrt(E2(a))
    h=x[1]-x[0]
    J=cumulative_trapezoid(a*a/E,x,initial=0)
    U=cumulative_trapezoid(1/(a*a*E),x,initial=0)
    lam=np.maximum(U[:,None]-U,0.)
    # Non-cancelling row-wise remaining displacement variance at each source time.
    B=-cumulative_trapezoid((lam**2*(a*a/E))[:,::-1],x[::-1],axis=1,initial=0)[:,::-1]+J*lam**2
    assert abs(B[-1,0]-.0048351896729)<.001*.0048351896729
    W=lam*(1.5*.315*h/(a*E))
    W[:,0]/=2
    init=1+a[0]**2*E[0]*lam[:,0]
    def amp(d):
        y=init*np.exp(-d*B[:,0])
        w=W*np.exp(-d*B)
        for j in range(1,N+1):
            y[j]+=w[j,:j]@y[:j]
        return y[-1]
    zero=amp(0)
    ode=solve_ivp(dust,[x[0],x[-1]],[1.,1.],rtol=1e-11,atol=1e-13,method='DOP853')
    assert ode.success and abs(zero/ode.y[0,-1]-1)<.001
    print('resolution cold-integral dust-ODE free-kernel',N,vals(zero,ode.y[0,-1],B[-1,0]))
    return lambda d:(amp(d)/zero)**2
f=response(512);g=response(1024)
d0=brentq(lambda x:g(x)-.9,0.,1.e4)
T=integ(ai,one/2,2)*4+integ(one/2,one,0)
for label,G0,_,_ in L:
    fac=float((A('6.74')*c/H0/Mpc)**2*coeff(G0)/H/H0)
    for mass in [5.,10.,float(limit(T,c/1000,G0)),100.]:
        d=fac*mass**(11./3)
        u=f(d);v=g(d)
        assert abs(u-v)<.003
        print('growth',label,'m d ballistic coarse fine',vals(mass,d,np.exp(-2*d*.0048351896729),u,v))
    print('90% sensitivity mass GeV',label,vals((d0/fac)**(3./11)))
