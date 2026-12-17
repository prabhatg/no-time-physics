"""Independent unscaled modes and Wronskian on both legs."""
import numpy as np
from scipy.integrate import solve_ivp, quad, simpson
from math import sin, cos, sqrt, pi, exp, expm1, asin, log, sinh, cosh, asinh
M=2.435e18
f=sqrt(M*.938272)
W=1555850**2/f
h0=f/(sqrt(3)*M)
x0=1e-4
l=-2*h0*x0**3
d=2*asin(sqrt((x0**4+expm1(l/2))/(2*exp(l/2))))
J=2*quad(lambda x:2*x*x*sqrt(max(0,1-x**4/2)),0,2**.25,epsabs=1e-12,epsrel=1e-12)[0]
print('separatrix integral',format(J,'.10g'),'current estimate',format(6*J,'.10g'))
def run(n,rtol):
    k=np.r_[np.geomspace(.003,.15,n),.003,.005,.02,.04,.1]
    y=np.r_[l,0.,0.,0.,np.ones(k.size),-1j*k,np.zeros(k.size)]
    def phase(u,y):
        e,N=y[:2].real
        delta=1e-5*sinh(u)
        c=-cos(delta)
        s=sign*sin(delta)
        E=exp(e)
        x=(-expm1(e/2)+2*sqrt(E)*sin(delta/2)**2)**.25
        h=h0*sqrt(E)
        v=-sqrt(2*E)*s
        dt=-sign*1e-5*cosh(u)/(4*sqrt(2)*x**3-3*h*s*c)
        return x,v,h,dt
    def ode(u,y):
        _,N,_,_=y[:4].real
        x,v,h,dt=phase(u,y)
        b,z,I=y[4:].reshape(3,-1)
        p2=k*k*exp(-2*N)
        hdot=-1.5*h0*h0*v*v
        db=-3*h*z+(8*x*x*(3-7*x**4)-p2)*b
        return np.r_[-3*h*v*v/exp(y[0].real),h,1.,v*v,z,db,exp(3*N)*(p2-3*hdot)*v*b]*dt
    def ratio(u,y):
        x,v,h,dt=phase(u,y)
        a=abs(y[4:4+n])
        return W/(2*pi*f*x)*sqrt(simpson((k[:n]*a)**2,x=np.log(k[:n])))
    for sign,lo,hi in [(-1,d,pi),(1,pi,0.)]:
        s=solve_ivp(ode,(asinh(lo*1e5),asinh(hi*1e5)),y,method='DOP853',rtol=rtol,atol=rtol*1e-4,
            events=lambda u,y:ratio(u,y)-.1)
        assert s.success
        y=s.y[:,-1]
        if sign<0:
            t=y[2].real
            continue
        x,v,h,dt=phase(0,y)
        b,z,I=y[4:].reshape(3,-1)
        _,N,T,A=y[:4].real
        acc=8*x**3*(1-x**4)
        err=abs(exp(3*N)*acc*b-I)
        first=s.t_events[0][0]
        xf,vf,_,_=phase(first,s.y_events[0][0])
        print('n tol timeFromOuter xFirstFlag tFlagFromOuter meanW xTurn radialRms/x rmsAfterRemovingKbelow.01 maxCurrentResidual')
        mask=k[:n]>.01
        cut=W/(2*pi*f*x)*sqrt(simpson(abs(k[:n][mask]*b[:n][mask])**2,x=np.log(k[:n][mask])))
        score=ratio(0,y)
        print(n,rtol,*('%.10g'%r for r in [T-t,xf,s.y_events[0][0,2].real-t,2*A/(T-t)-1,x,score,cut,max(err)]))
        print('k current relativeToEstimate')
        for K,vv in zip(k[-5:],abs(I[-5:])):
            print('%.5g %.10g %.10g'%(K,vv,vv/(6*J)))
        assert max(err)<.01 and cut>1
        return score
a=run(81,3e-10)
b=run(161,2e-11)
assert abs(a-b)<.001 and abs(b-3.4531047)<.001
