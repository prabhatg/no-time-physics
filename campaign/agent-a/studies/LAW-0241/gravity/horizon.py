"""Future horizon shapes and local sensitivity, actual six AP bins and one chronometer."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar, minimize
from math import log,pi,sqrt
z,dm,sm,dh,sh,r=np.loadtxt('desi.txt',usecols=(1,2,3,4,5,6)).T
x=-np.log1p(np.r_[.12,z])
L,rad,H=.69991,.00009,67.4
alpha=2*pi/log(2)
def calc(c,o=L,h=H,tol=2e-11,ret=False):
    def E2(a,d):
        return (1-rad-o)*np.exp(-3*a)+rad*np.exp(-4*a)+np.exp(d)
    def deriv(a,y):
        d,chi=y
        e=sqrt(E2(a,d))
        return (0 if c==0 else -2+2*np.exp(.5*d)/(c*e),-np.exp(-a)/e)
    y=solve_ivp(deriv,(0.,x[-1]),[log(o),0.],rtol=tol,atol=tol/100,method='DOP853',t_eval=x)
    assert y.success
    E=np.sqrt(E2(x,y.y[0]))
    if c>0:
        expected=c/np.sqrt(o)+y.y[1]
        actual=c*np.exp(-x-y.y[0]/2.)
        assert max(abs(expected-actual))<1e-7
    F=E[1:]*y.y[1,1:]
    if ret:return np.r_[F,h*E[0]]
    # residuals, not log-likelihood derivatives
    return np.r_[(dm-F*dh)/np.sqrt(sm**2+F**2*sh**2-2*F*r*sm*sh),(h*E[0]-71.33)/4.20]
def score(c,o=L,h=H,tol=2e-11):
    r=calc(c,o,h,tol)
    return r@r
def free(one=False,profile=False):
    def loss(t):
        r=calc(1 if one else np.exp(t[0]),t[-1])
        return r[:-1]@r[:-1] if profile else r@r
    runs=[]
    for c in [.25,1.,2.5]:
        for o in [.5,.85]:
            y=minimize(loss,[o] if one else [log(c),o],method='L-BFGS-B',
                    bounds=([] if one else [(log(.2),log(3))])+[(.4,.9)],tol=1e-10)
            runs.append(y)
    best=min(runs,key=lambda y:y.fun)
    c=1 if one else np.exp(best.x[0]);o=best.x[-1]
    assert best.success and sum(a.fun<best.fun+1e-5 for a in runs)>=2
    return c,o,71.33/calc(c,o,1,ret=True)[-1] if profile else H
def show(label,*v): print(label,*('%.8g'%a for a in v))
def trace(c,o,h):
    r=calc(c,o,h)
    assert abs(r@r-score(c,o,h,2e-13))<1e-6
    show('c Omega H w0 AP H12 total Rtoday/ref',c,o,h,-1 if c==0 else -1/3-2*sqrt(o)/(3*c),r[:-1]@r[:-1],r[-1]*4.2+71.33,r@r,alpha*o*(h/H)**2 if c else 0)
    if c==0:return
    X=np.log([c,o,h])
    y=calc(c,o,h,ret=True)
    # Gaussian distance-pair nuisance (unknown D_H per bin) profiled at the
    # weighted projection of observed (M,R) on (F,1).
    F=y[:-1]
    V=sm**2+F**2*sh**2-2*F*rho*sm*sh
    Dhat=(dh*(sm**2-F*rho*sm*sh)+dm*(F*sh**2-rho*sm*sh))/V
    def fisher(eps):
        def fn(a):return calc(*np.exp(a),ret=True,tol=2e-13)
        J=np.array([(fn(X+a)-fn(X-a))/(2*eps) for a in np.eye(3)*eps]).T
        A=J*np.r_[Dhat/np.sqrt(V),1/4.20][:,None]
        return A.T@A
    G=fisher(1e-5)
    assert np.allclose(G,fisher(5e-5),rtol=1e-4,atol=1e-7)
    cov=np.linalg.inv(G)
    eff=lambda v:1/(np.array(v)@cov@np.array(v))
    # f=c². local fisher of log density in horizon and fixed reference units
    show('I(log c) fixed/free, I(f) free, I(log R L2 / 3M2), I(log Rtoday) free',
        G[0,0],1/cov[0,0],1/(4*c**4*cov[0,0]),1/(4*cov[0,0]),eff([0,1,2]))
rho=r
trace(0,L,H)
trace(1,L,H)
fit=minimize_scalar(lambda t:score(t),bounds=(.2,3),method='bounded',options={'xatol':1e-9})
assert fit.success
trace(fit.x,L,H)
for one,profile in [(True,False),(False,False),(False,True)]:
    trace(*free(one,profile))
# At c<=3 the tail exp(-x sqrt(Omega0)/c) bounds remaining comoving fraction
show('remaining future fraction ceiling at ln a=80 for full c Omega scan',np.exp(-80*sqrt(.4)/3))
flat=minimize_scalar(lambda o:score(0,o),bounds=(.4,.9),method='bounded',options={'xatol':1.e-10})
trace(0,flat.x,H)
flat2=minimize_scalar(lambda o:sum(calc(0,o,H)[:-1]**2),bounds=(.4,.9),method='bounded',options={'xatol':1.e-10})
trace(0,flat2.x,71.33/calc(0,flat2.x,1,ret=True)[-1])
