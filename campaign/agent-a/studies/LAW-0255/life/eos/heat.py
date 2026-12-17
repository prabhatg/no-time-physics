import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.ndimage import gaussian_filter1d
from math import pi,sqrt
from numpy.polynomial import Polynomial
M=2.435e27
T0=2.348e-4
s0=2*pi**2/45*3.91*T0**3
baryon=.02237*3*M*M*(1e5/3.0856775814913673e22*6.582119569e-16)**2
t,delta,ed,p,ep,e,ee,CV,ecv,cs,ecs=np.loadtxt('plasma.csv',delimiter=',',skiprows=1).T
assert len(t)==901 and abs(e-3*p-delta).max()<3e-6
def out(*args):print(' '.join(i if isinstance(i,str) else '%.9g'%i for i in args),flush=True)
def family(name,samples=20001):
    g=CV-3*(e+p)
    T=np.linspace(t[0],t[-1],samples)
    if name=='direct':
        d=CubicSpline(t,delta)
        y=T*d(T,1)+4*d(T)
    else:
        if name in ['high','low']:g=g+ecv*(1 if name=='high' else -1)
        y=CubicSpline(t,g)(T)
        if name.startswith('smooth'):
            width=float(name[6:])
            # linear continuation through ends
            y=gaussian_filter1d(y,width/(T[1]-T[0]),mode='reflect')
            mask=np.clip(np.minimum(T-T[0],T[-1]-T)/(width*3),0,1)
            y=mask*y+(1-mask)*CubicSpline(t,g)(T)
    s=e[0]+p[0]+cumulative_simpson(y/T,x=T,initial=0)
    tr=delta[0]*T[0]**4+cumulative_simpson(y*T**3,x=T,initial=0)
    A=-3*T*s/(3*s+y)
    r=(3*s*T**4+tr)/4
    assert np.min(-A/T)>0 and np.max(-A/T)<3
    return CubicSpline(T,np.c_[r,tr,A,y*T**3*A,s*T**3])
def run(model,m,start=170.,end=140.,order=2,step=.035,tol=1e-9,linear=False):
    C=3*M*M*(m*.001)**2
    unit=1e36/C
    # At fixed T the quasi-static solution includes p0 = -F'' - 3h F'.
    def particular(T):
        r,F,A,U,s=model(T)*[unit,unit,1.,unit,1e27]
        # Local polynomial fit to the slowly varying exterior, using ±0.5 GeV where available
        q=np.linspace(max(T-.5,t[0]),min(T+.5,t[-1]),41)
        a,b,c,d,_=model(q).T
        f=Polynomial.fit(q-T,d*unit,4)
        aa=Polynomial.fit(q-T,c,4)
        pp=-a*unit*(f(q-T)+aa(q-T)*f.deriv()(q-T))-b*unit*f(q-T)/2
        p0=Polynomial.fit(q-T,pp,3)
        return r,F,U*sqrt(r),p0(0),sqrt(r)*A*p0.deriv()(0),s
    r,F,V,p0,v0,_=particular(start)
    initial=[p0 if order>=2 else 0,V+v0 if order>=2 else V if order else 0.]
    def ode(T,x):
        r,F,A,U,_=model(T)
        Y=x[0]+F*unit
        V=x[1]
        h=sqrt(r*unit) if linear else (sqrt(V*V+(1+Y)*(4*r*unit+Y*Y))-V)/(2*(1+Y))
        return (V/h-U*unit)/A,(-x[0]/h-3*V)/A
    sol=solve_ivp(ode,(start,end),initial,method='DOP853',atol=tol*1e-11,rtol=tol,max_step=step,dense_output=True)
    assert sol.success
    def ratio(T,subtract=True):
        r,F,V,p0,v0,s=particular(T)
        q,u=sol.sol(T)
        P=q-p0 if subtract else q
        Vosc=u-V-v0 if subtract else u-V
        return C/4*(P**2+Vosc**2/(1+q+F))/sqrt(1+q+F)*s0/(s*baryon)
    return ratio
masses=[3.8280426,4.3663323,20.]
if __name__=='__main__':
    out('input g derivative thermal peak T R=trace_dot/(Htrace)')
    base=family('base')
    R=base(t)[:,3]/base(t)[:,1]
    for T in [140.,155.,159.5,t[R.argmin()],161.,165.,170.]:
        a,b,c,d,q=base(T)
        out(T,d/b,b/T**4,-c/3/T)
    for name in ['base','direct','high','low','smooth0.1','smooth0.25']:
        model=family(name)
        a,b,c,d,q=model(t).T
        out(name,'max abs discrepancies D e cs2',max(abs(b/t**4-delta)),max(abs(a/t**4-e)),max(abs(-c/3/t-cs)))
        out('m ratio140 ratio142 ratio145')
        for m in masses:
            f=run(model,m)
            out(m,f(140),f(142),f(145))
    out('m main fine linear starts169/168 noaccel zeroV rawend')
    fine=family('base',40001)
    for m in masses:
        f=run(base,m)
        z=run(fine,m,step=.015,tol=1e-10)(140)
        out(m,f(140),z,run(base,m,linear=True)(140),*(run(base,m,T)(140) for T in (169.,168.)),*(run(base,m,order=i)(140) for i in (1,0)),f(140,False))
        assert abs(z-f(140)) < 1e-5+1e-4*z
