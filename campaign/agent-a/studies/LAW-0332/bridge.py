"""One-excitation mediator, thermal force spectroscopy and count trials."""
import numpy as np
from scipy.linalg import eigh,expm
from scipy.integrate import solve_ivp
def bridge(j,x):
    return np.array([[x,j,0],[j,0,j],[0,j,-x]],float)
def state(H):
    e,Q=eigh(H)
    p=np.exp(-e)
    return (Q*(p/p.sum()))@Q.T
def gain(a):return 2*np.sinh(a)/(a*(1+2*np.cosh(a)))
def path(j,h,t):
    H=bridge(j,0)
    rho=state(H)
    def prop(s,y):
        return (-1j*bridge(j,h*s/t)@y.reshape(3,3)).ravel()
    ans=solve_ivp(prop,[0,t],np.eye(3,dtype=complex).ravel(),rtol=1e-12,atol=1e-14,method='DOP853')
    assert ans.success
    P=ans.y[:,-1].reshape(3,3)
    def val(U,x):
        R=U@rho@U.conj().T
        return (.4*(x/h)**2+2*np.trace(bridge(j,x)@R-H@rho).real/h**2,R)
    w,_=val(P,h)
    c,Y=val(P.T@P,0)
    assert c>-1e-6
    return w,c,np.max(abs((Y-rho).diagonal()))
for j in (.1,.01,.001):
    a=np.sqrt(2)*j;t0=np.pi/a
    H=bridge(j,0)
    R=state(H)
    off=state(np.zeros((3,3)))
    df=-np.log((1+2*np.cosh(a))/3)
    print('J gap transfer_time K dF Woff',j,a,t0,.4-gain(a),df,-np.trace(H@R))
    for time in [t0/2,t0]:
        P=abs(expm(-1j*H*time)[:,0])**2
        assert abs(P[2]-np.sin(a*time/2)**4)<1e-12
        print('pulse L M R',*P)
    for d in (0.,j,4*j):
        r=np.hypot(a,d)
        print('bias best transfer Kpop',d,(a/r)**4,.4-gain(r)*a*a/r**2)
    # One dark fourth site at zero energy in same one-particle sector.
    print('spectator K',.4-2*np.sinh(a)/(a*(2+2*np.cosh(a))))
    for time in (t0,2*t0):
        print('time linear K',time,.4-gain(a)*(1-np.sinc(a*time/(2*np.pi))**2))
        for h in (.001,.01):
            w,c,reset=path(j,h,time)
            print('h work cycle middle_and_ends_max_reset',h,w,c,reset)
            if j==.01 and h==.001 and time==2*t0:assert w<0
print('two level control')
for g in (.1,.01,.001):
    b=np.tanh(g)/g
    for f in (0,1,4):
        R=g*np.hypot(1,f)
        loss=np.tanh(R)/R/(1+f*f)
        print('g d/g adiabatic gain fraction',g,f,loss/b)
        if f==1:assert loss/b<.5
    print('K secant h/g=.1,1,4',*[.5-2*b/(np.hypot(1,f)+1) for f in (.1,1,4)])
    print('K ramp gT=.1,1,3,10',*[.5-b*(1-np.sinc(f/np.pi)**2) for f in (.1,1,3,10)])
rng=np.random.default_rng(33201)
j=.01;x=.01;a=np.sqrt(2)*j
r=np.hypot(x,a)
p=np.diag(state(bridge(j,x)))
assert abs(p[2]-p[0]-x*gain(r))<1e-12
n=4096**2
from scipy.optimize import brentq
counts=rng.multinomial(4096,p,size=4096).sum(0)
y=(counts[2]-counts[0])/n
mean=lambda u:u*gain(np.hypot(u,a))
est=brentq(lambda u:mean(u)-y,-1,1)
se=np.sqrt((p[0]+p[2]-mean(x)**2)/n)/((mean(x+1e-6)-mean(x-1e-6))/2e-6)
print('counts',*counts,'x se',est,se)
assert abs(est-x)<5*se
t=np.pi/a
# Expected reference ticks per event unit is one. Ruler 100 per span.
ticks=rng.poisson(t,4096).sum()
marks=rng.poisson(100*(1+x),4096).sum()
print('reference ticks t se, mark reading x se',ticks,ticks/4096,np.sqrt(t/4096),marks/409600-1,np.sqrt((1+x)/409600))
assert abs(ticks/4096-t)<5*np.sqrt(t/4096)
print('three-outcome entropy per trial, total',-p@np.log(p),-n*(p@np.log(p)))
# Endpoint measurement destroys coherence. Include change of mean energy.
H=bridge(j,x)
print('dephasing energy',np.trace(H@(np.diag(p)-state(H))))
print('exact gap-scaled work at half and full time',.4-gain(a)*(1-4/np.pi**2),.4-gain(a))
