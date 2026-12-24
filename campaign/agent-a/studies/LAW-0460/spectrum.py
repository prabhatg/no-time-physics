"""Critical pair susceptibility, second sheet, and a finite passive realization."""
import numpy as np
from math import pi,sqrt,exp,log
from scipy.integrate import quad
from scipy.optimize import brentq,root
from scipy.linalg import eigh
def out(k,*v): print(k,*(f'{i:.10g}' for i in v))
def bare(x):
    return .5-x+x*x*np.log1p(1/x)
def chi(x):
    return bare(x)/(1-2*bare(x))
def rho(u):
    if u==0:return .25
    if u==1:return 0.
    return .25/((1+u*log((1-u)/u))**2+(pi*u)**2)
def integ(f):
    v,e=quad(f,0,1,epsabs=1e-12,epsrel=2e-11,limit=350)
    return v
def moment(n):return integ(lambda u:rho(u)*u**n)
def force(R):
    return 4*integ(lambda t:2*t*rho(t*t)*exp(-R*t)*(1+R*t))
def pot(R):
    return 4*integ(lambda t:2*t*rho(t*t)*exp(-R*t))
def pole(k,a):
    h=a*k*k
    b=1+h
    assert b>0
    def equation(t):
        L=np.log(1-t)-np.log(-t)+(2j*pi if h>0 else 0)
        return h-2*t-2*t*t*L
    if a<0:
        t=brentq(lambda u:equation(u),-1,-1e-15,xtol=1e-16)
        Z=1/(4*integ(lambda s:(s/(b*(s-t)))**2))
    else:
        def vec(x):
            r=equation(complex(*x))
            return [r.real,r.imag]
        r=root(vec,[h/2,-pi*h*h/4],tol=1e-11)
        t=complex(*r.x)
        assert t.imag<0
        Z=0
    assert abs(equation(t))<1e-11
    return (1-a/2)*k*k+b*t,Z
def midpoint(n):
    s=(np.arange(n)+.5)/n
    w=s/np.sqrt(n)
    return s,w,np.diag(s)-2*np.outer(w,w)
def bench(n):
    s,w,H=midpoint(n)
    x=.25
    A=np.stack([s,s*s/(s+x)])
    # Discrete analogue of a reversed middle band. Two boundary gains enforce both constraints.
    q=np.where((s>.36179686)&(s<.79429023),-1.,1.)
    best=None
    for i in sorted(range(n),key=lambda m:abs(s[m]-.36179686)):
        for j in sorted(range(i+1,n),key=lambda m:abs(s[m]-.79429023)):
            r=q.copy()
            r[[i,j]]=0
            r[[i,j]]=np.linalg.solve(A[:,[i,j]],-A@r)
            if np.max(abs(r))<=1+1e-10:
                best=(i,j,r)
                break
        if best:break
    i,j,q=best
    assert np.max(abs(A@q))<1e-10
    h=q*w
    R=H-1.6*np.outer(h,h)
    def read(B,y):return y@np.linalg.solve(B+x*np.eye(n),y)
    B=read(H,h)
    assert abs(read(H,w)-read(R,w))<2e-13
    assert abs(read(R,h)-B/(1-1.6*B))<1e-12
    assert abs(R@np.ones(n)).max()<1e-12 and np.linalg.eigvalsh(R)[0]>-1e-12
    out('bench N index0 q index1 q chiW chiH chiR ratio',n,i,q[i],j,q[j],read(H,w),B,read(R,h),read(R,h)/B)
    return q
if __name__=='__main__':
    out('continuum moments',*[moment(j) for j in range(4)])
    assert abs(moment(0)-1/12)<1e-10 and abs(moment(1)-1/36)<1e-10
    for x in [1,.25,.01,1e-4,1e-6]:
        rec=.25/x+integ(lambda s:rho(s)/(s+x))
        assert abs(chi(x)/rec-1)<1e-9
        out('x scaled_dressed scaled_bare',x,x*chi(x),x*bare(x))
    for g in [1.8,2.02,2.2]:
        if g<2:out('subcritical static',g,.5/(1-g/2))
        else:out('supercritical negative eigenvalue',g,-brentq(lambda x:g*bare(x)-1,1e-8,1))
    for R in [1,2,5,10,20,50,100,300,1000]:
        out('R potential force scaled_p scaled_f',R,pot(R),force(R),pot(R)*R**2,force(R)*R**2)
    for k in [.5,.25,.125,.0625,.03125,.015625]:
        for a in [.4,-.4]:
            E,Z=pole(k,a)
            out('k a realE HWHM_E relative_to_leading Z',k,a,E.real,-E.imag,-4*E.imag/(pi*a*a*k**4),Z)
    for n in (8,16,32,64,128,256,512):
        s,w,H=midpoint(n)
        e,U=eigh(H)
        v=(w@U)**2
        assert abs(e[0])<1e-13 and abs(v[0]-.25)<1e-12
        rec=sum(v/(.25+e))
        out('N min_positive fraction chi025',n,e[1],v[0]/sum(v),rec)
        for a in (.4,-.4):
            k=.5
            edge=(1-a/2)*k*k
            z,V=eigh(H+np.diag((1+a*(s-.5))*k*k))
            b=(w@V)**2
            out('N a min_minus_edge largest_weight',n,a,z[0]-edge,max(b))
    for n in [16,32,64]:bench(n)
    out('32 gains',*bench(32))
