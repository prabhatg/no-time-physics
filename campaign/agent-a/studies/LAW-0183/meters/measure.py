"""Volterra detector on a Dirac sheet and a continuous transverse Maxwell mode."""
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import expm
from scipy.integrate import quad
from math import pi, sqrt,exp
K=54.93/(4*pi)
R=np.array([0.,16.,24.,32.])
GAM=.25
def nodes(n):
    x,p=roots_legendre(n)
    p*=(1-x*x)**4
    return x,p/p.sum()
def free(n,dt,m,v,bulk=False):
    x,w=nodes(n);p=.6+.5*x
    t=np.arange(round(640/dt)+1)*dt
    proj=(w*np.exp(1j*R[:,None]*p))
    if bulk:
        # normal mixture by recurrence. Reanchor every 512 steps.
        E=np.hypot(p[:,None],.6*x[None,:])
        rot=np.exp(-1j*dt*E)
        F=np.empty((n,len(t)),complex)
        for j in range(len(t)):
            if j%512==0:z=np.exp(-1j*t[j]*E)
            F[:,j]=z@w
            z*=rot
        S=proj@F
    else:
        E=np.hypot(m,v*p)
        S=proj@np.exp(-1j*E[:,None]*t)
    return t,S
def absorb(S,t,loss,gamma=GAM):
    n=len(t)
    d=(t[1]-t[0])*gamma/2
    f=S*np.exp(-loss*t/2)
    g=f[0].copy()
    rhs=f+d*f[:,:1]*g/2
    g[0]*=.5
    M=4*2**int(np.ceil(np.log2(n)))
    sol=np.fft.ifft(np.fft.fft(rhs,M,axis=1)/(1+d*np.fft.fft(g,M)),axis=1)[:,:n]
    assert np.max(abs(sol[:,0]-S[:,0]))<2e-11
    return sol
def integrate(x,t):
    return np.trapezoid(x,t,axis=-1)
def rates(S,t,loss):
    return GAM*abs(absorb(S,t,loss))**2
def flight(S,t):
    Pa=integrate(rates(S,t,.05),t)
    Pb=integrate(rates(S,t,.1),t)
    assert np.min(Pb)>0 and np.max(Pa)<1 and (Pa>Pb).all()
    T=np.log(Pa/Pb)/.05
    return np.vstack([Pa,Pb,T,16*(T-T[0])/(T[1]-T[0])])
def work(m,v):
    def V(r):
        residual=quad(lambda y:sqrt(y*(1-y))*exp(-m*r/(v*sqrt(y*(1-y)))),0.,1.,epsabs=1e-13)[0]
        return (1-residual/(2*pi*K*v))/(4*pi*K*r)
    return np.array([V(r) for r in R[1:]])
def latched(n,t,arrival,bulk):
    x,w=nodes(n)
    Z=[w@np.exp(-1j*np.hypot(p,.6*x[:,None]*bulk)*t) for p in [.3,.6]]
    z1,z2=Z
    success=integrate(arrival*(abs(z1)**2+abs(z2)**2)/2,t)
    coherence=integrate(arrival*z1*z2.conj(),t)
    hit=integrate(arrival,t)
    loss=1-hit;reject=hit-success
    assert abs(coherence)<=success+1e-10 and reject>-1e-10
    pp,pm=(success+coherence.real)/2,(success-coherence.real)/2
    assert abs(pp+pm+loss+reject-1)<1e-10
    return np.array([pp,pm,loss,max(0,reject),coherence.real,coherence.imag,abs(coherence),abs(coherence)/success])
def checks():
    # finite discrete modes independent direct first-jump integration
    n=8;x,w=nodes(n);p=.6+.5*x
    E=np.hypot(.1,.8*p)
    s=np.sqrt(w)
    d=s*np.exp(-1j*16*p)
    L=-1j*np.diag(E)-GAM/2*np.outer(d,d.conj())-.025*np.eye(n)
    for h in [.125,.0625]:
        t,S=free(n,h,.1,.8)
        val=absorb(S,t,.05)
        a=expm(L*h)
        state=s.copy();hist=[];norm=[]
        for _ in t:
            hist.append(np.vdot(d,state));norm.append(np.vdot(state,state).real)
            state=a@state
        err=max(abs(hist-val[1]))
        balance=GAM*integrate(abs(np.array(hist))**2,t)+.05*integrate(np.array(norm),t)
        # amplitude rescaling t-> t/.9 gives identical counts
        vb=absorb(S,t/.9,.9*.05,.9*GAM)
        assert abs(.9*GAM*integrate(abs(vb[1])**2,t/.9)-GAM*integrate(abs(val[1])**2,t))<1e-12
        print('direct h %.4f max_error %.8g hit+loss %.9f'%(h,err,balance))
        assert err<2e-4 and abs(balance-1)<1e-4
def line(*x):return ' '.join('%.9f'%q for q in x)
def trial(n,h):
    measurements={};clocks={}
    t,CS=free(n,h,0.,1.)
    measurements['collimated']=flight(CS,t)
    _,BS=free(n,h,0.,1.,True)
    measurements['bulk']=flight(BS,t)
    assert max(abs(BS[:,0]-CS[:,0]))<1e-11
    for m in [.1,0.]:
        for v in [.8,1.]:
            name='sheet_%.1f_%.1f'%(m,v)
            _,S=free(n,h,m,v)
            measurements[name]=flight(S,t)
            for k in [1,3]:
                a=rates(S,t,.05)[k]
                for z in [0,1]:
                    clocks[name+'_%d_%d'%(R[k],z)]=latched(n,t,a,z)
    assert np.max(abs(measurements['collimated']-measurements['sheet_0.0_1.0']))<1.e-10
    return measurements,clocks
if __name__=='__main__':
    checks()
    previous=None
    for n,h in [(256,.125),(320,.0625)]:
        study=trial(n,h)
        print('quadrature n',n,'step',h)
        print('name R P.05 P.10 hazard_delay inferred')
        for name,f in study[0].items():
            for r,row in zip(R,f.T):print(name,line(r,*row))
        print('name_R_bulk plus minus stop_loss normal_reject Re Im incident_mod conditional_V')
        for name,c in study[1].items():print(name,line(*c))
        if previous:
            for j in [0,1]:
                d=np.array([study[j][k]-previous[j][k] for k in study[j]])
                if j==0:
                    print('max flight probability shift %.9f'%abs(d[:,:2,:]).max())
                    print('max fractional range shift %.9f'%abs(d[:,3,2:]/R[2:]).max())
                else:
                    print('max port probability shift %.9f'%abs(d[:,:4]).max())
        previous=study
    print('static m v V16 V24 V32 L24 L32')
    for m in [.1,0.]:
        for v in [.8,1.]:
            V=work(m,v)
            print(line(m,v,*V,*list(16*V[0]/V[1:])))
