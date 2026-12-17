"""Cross-check with the curvature equation h_x and independent endpoint evaluation."""
import numpy as np
from scipy.integrate import solve_ivp
from shift import bath
from hot import *
from flint import arb as A,ctx
ctx.prec=100
def bound(m,Y,V,H,r):
    d=H*(-V)-Y
    width=(1+5*d/(4*r)).log()/A('2.5')
    out('m D_lower stiff_min',m,float(d.lower()),float(width.lower()))
    assert width > A('.00105' if m<10 else '.000425')
bound(mfit,A('.0024'),A('-.0544'),A('25.68'),A(660))
bound(20.,A('.00077'),A('-.00609'),A('6.97'),A(49))
for m in [mfit,20.]:
    R=Response(model,m)
    for line in open('shift.log'):
        if line.startswith('m centers'):
            data=list(map(float,line.split()[6:]))
            if data[0]==m:break
    assert data[0]==m
    peaks=data[1:3]
    arr=data[5:7]
    top=np.log(10000/T0)
    def ode(x,z):
        Y,h=z
        e,f,d=bath(x,arr,peaks)
        r=e*R.unit*(T0*np.exp(x))**4
        return d*(1+Y-(r+Y*Y/4)/(h*h)),d*(2*h-Y/(2*h))
    e,f,d=bath(top,arr,peaks)
    sol=solve_ivp(ode,(top,0),[0,np.sqrt(e*R.unit*1e16)],rtol=1e-13,atol=[1e-19,1e-17],method='DOP853',max_step=.006)
    assert sol.success
    y,h=sol.y[:,-1]
    r,F,*_=R.i
    V=(r+y*y/4)/h-(1+y)*h
    ans,det=R.independent([y-F,V],.012)
    out('m rounded pulse Y V score section',m,y,V,ans,det)
    assert abs(ans-1)<.001 and abs(det-1)<1e-4
