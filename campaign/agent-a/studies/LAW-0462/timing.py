"""Fixed-trajectory power audit. Executed as a script after waves.py."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize_scalar
def response(x):
    return ((1+x)**4.5+np.maximum(x-1,0)**4.5)/(2*x**2.5)
floor=1.8**4.5/(12*.8**2)
def out(*a):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in a))
def power(d):
    z=norm.ppf(.975)
    return norm.sf(z-d)+norm.cdf(-z-d)
def coeff(e,N):
    m=2*np.pi*np.arange(N)/N
    E=m.copy()
    for _ in range(12): E-=(E-e*np.sin(E)-m)/(1-e*np.cos(E))
    x,y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
    n=np.arange(1,171,dtype=float)
    a,b,c=np.fft.rfft([x*x,y*y,x*y])[:,1:171]/N
    tr=abs(a+b)**2*n**6
    st=(abs(a)**2+abs(b)**2+2*abs(c)**2)*n**6-tr/3
    w=(st/6+5*tr/36)/st.sum()
    assert abs(w.sum()-1/6-5*e*e*(1+e**2/4)/(576*(1+73*e**2/24+37*e**4/96)))<1e-11
    return n,w
for name,e,y,s in [('J0737',.087777023,.999963,.000063),('B1913',.617133,.9983,.0016)]:
    for sigma in [s,.01]:
        out(name,'sigma, 90pct separation, power at floor',sigma,(norm.ppf(.975)+norm.ppf(.9))*sigma,power((floor-1)/sigma))
        logB=((y-1)**2-(y-floor)**2)/(2*sigma**2)
        out('observed, log BF ceiling vs unit flux, vs fixed tensor with same flux',y,logB,logB)
    for N in [1024,2048]:
        n,w=coeff(e,N)
        fn=lambda x:w@response(n*x)
        opt=minimize_scalar(fn,bounds=(.001,5),method='bounded',options={'xatol':1e-11})
        out(name,'samples, scalar control, optimal orbital x, min flux ratio, value at x=.01',N,w.sum(),opt.x,opt.fun,fn(.01))
        assert opt.fun>=floor
        if N==1024:first=opt.fun
        else:assert abs(opt.fun-first)<1e-9
