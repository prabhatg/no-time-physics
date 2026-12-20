"""Independent finite-slab direct cone and extrema. H enters only the evaluator."""
import numpy as np
from scipy.integrate import quad, solve_ivp

n=16384
rng=np.random.default_rng(34601)

def score(name,value,target,missing=None):
    err=value/target-1
    rms=np.mean(err**2)**.5
    p=np.mean(abs(err)<.01)
    mid=(p+1.96**2/(2*n))/(1+1.96**2/n)
    half=1.96*np.sqrt(p*(1-p)/n+1.96**2/(4*n*n))/(1+1.96**2/n)
    print(name,np.count_nonzero(value==0 if missing is None else missing),*[f'{s:.8g}' for s in
        (rms,*np.quantile(err,[.025,.5,.975]),p,max(0,mid-half),min(1,mid+half))],rms<.01)

def clock(atten,m,xi):
    # atten is log abs launch peak over opposite peak, zero if absent
    nu=np.divide(1.5*np.pi,atten,out=np.zeros(n),where=atten>0)
    mu2=nu**2+2.25-12*xi
    valid=(atten>0)&(mu2>0)
    H=np.divide(m,np.sqrt(np.maximum(mu2,0)),out=np.zeros(n),where=valid)
    period=np.divide(np.pi,nu*H,out=np.zeros(n),where=valid)
    return H,period

def echo(F,current,previous,B,h):
    length=B*np.sqrt(3*current/np.maximum(F,1))*(F>0)
    q=(np.sqrt(current/np.maximum(previous,1))-1)/2
    valid=(previous>0)&(current>0)&(q>0)&(q<1)
    q=np.where(valid,q,0)
    delta=2*np.arctanh(q)
    duration=np.divide(delta,h,out=np.zeros(n),where=h>0)
    inferred=np.divide(delta*length,q,out=np.zeros(n),where=valid)
    past=np.divide(F,3*(h*B)**2,out=np.zeros(n),where=h>0)
    return length,duration,inferred,past,q

def checks(mu,xi):
    v2=mu**2+12*xi-2.25
    # remove Hubble damping in the numerical check to keep late amplitudes resolved
    def extreme(x,y):
        return y[1]-1.5*y[0]
    def rhs(x,y):
        return (y[1],-v2*y[0])
    roots=[]
    for padding in (0,1,10,30):
        out=solve_ivp(rhs,(0,30+padding),(1,1.5),events=extreme,dense_output=True,
                      method='DOP853',rtol=1e-12,atol=1e-14,max_step=.1)
        assert out.success
        rk=out.t_events[0]
        roots.append(rk[(rk>1e-6)&(rk<30)])
    assert all(np.allclose(k,roots[0],rtol=0,atol=1e-10) for k in roots)
    if v2<=0:
        assert len(roots[0])==0
        print('no_periodic_extrema',mu,xi,v2)
        return 0.
    half=np.pi/np.sqrt(v2)
    expected=np.arange(half,30,half)
    assert np.allclose(roots[0],expected,rtol=0,atol=1e-10)
    peaks=np.abs(out.sol(roots[0])[0])*np.exp(-1.5*roots[0])
    assert np.allclose(peaks,np.exp(-1.5*expected),rtol=1e-10,atol=0)
    print('mu xi half_H peak_ratio available visible',mu,xi,f'{half:.10g}',
          f'{peaks[0]:.10g}',len(peaks),sum(peaks>=1e-6))
    return half

def cone(N):
    # radial integral with x=log(1+Hr)
    a=quad(lambda x:(1-np.exp(-x))*np.exp(-x),0,N,epsabs=1e-14,epsrel=1e-13)[0]
    assert abs(a-.5*(-np.expm1(-N))**2)<1e-13
    return a

print('score missing rms q025 q50 q975 within1pct Wilson95_lo hi pass')
H=1.37
B=1/H
q0=.1
L=q0/H
D=2*np.arctanh(q0)/H
for mu in [.1,.3]:
    m=mu*H
    assert checks(mu,1/6)==0.
    assert not np.any(clock(np.zeros(n),m,1/6)[0])
    half=checks(mu,.5)
    for dose in (1.,1e10):
        kappa=dose*m**2/6
        means=[kappa*1.5*B**2,
               *[kappa/H**2*cone(-np.log1p(-q)) for q in
                 (q0,q0/(1+2*q0),1.8*q0/(1+.8*q0))],
               kappa/H**2*cone(30)]
        F,E,Eprev,Eslow,W=rng.poisson(means,size=(n,5)).T
        print('mu dose F E Eprev Eslow W',mu,dose,*[f'{s:.9g}' for s in means])
        score('actual_past',W,means[-1])
        for sigma in (1e-5,.001):
            print('sigma',sigma)
            a,b=rng.normal(0,sigma,(2,n))
            h,period=clock(1.5*half+a-b,m,.5)
            length,dt,dc,past,q=echo(F,E,Eprev,B,h)
            score('clock_half',period,half/H)
            score('echo_dt_clock',dt,D)
            score('past_forecast',past,means[-1])
            score('past_vs_actual',past-W+means[-1],means[-1],(past==0)|(W==0))
            if sigma==1e-5:
                assert not np.any(echo(F,E*0,Eprev*0,B,h*0)[0])
                score('echo_dt_cone',dc,D)
                score('reflection_L',length,L)
                score('L_hidden_dwell',length,.8*L)
                expected=E*(2/(1+q))**2
                delay=np.sqrt(Eslow/np.maximum(E,1))
                alpha=delay*(1-q)/np.maximum(1-q*delay,1e-12)
                repaired=np.where((q>0)&(alpha>=1)&(alpha<=2),length*(alpha-1),0)
                score('L_after_second',repaired,.8*L)
                print('slower_gate_nonempty_failed_1pct',sum((E*Eslow>0)&(abs(Eslow-expected)>.01*expected)))
