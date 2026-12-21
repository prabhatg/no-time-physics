"""Prediction from a differential clock, against an independent count and cross-arm reader."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi,log
profiles=np.array([[0.]*4,[.6]*4,[.6,.6,-.6,-.6],[.9,.9,.2,.2],[.2,.2,.9,.9]])
d=1e-6
slope=7/9
T=1.2
def mat(x,h):
    # x is signed square root of K. h is the cell width.
    a=np.cos(x*h)
    v=h*np.sinc(x*h/pi)
    q=(x*h)**2
    v=np.where(abs(q)<0.002,h*(1-q/6+q**2/120-q**3/5040+q**4/362880),v)
    return a,v,-x*x*v,a
def product(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def propagated(freq,width,probe=0):
    M=(1.,0.,0.,1.)
    for i in range(4):
        x=np.sqrt(freq[...,i]**2+probe)
        M=product(mat(x,width[...,i]),M)
    return M
def observables(freq,width):
    B,D,P,_=propagated(freq,width)
    v=propagated(freq,width,1.e-20j)[1]
    F=-6*v.imag/1.e-20/D
    return F,B,P
def const(x):
    # Analytic small-x limit, avoid cancellation
    x=np.asarray(x)
    f=x*x
    safe=np.where(abs(x)<.02,1,x)
    return np.where(abs(x)<.02,1+f/15+2*f**2/315+f**3/1575,
                    3*(1-safe/np.tan(safe))/safe**2)
def quad(p,N):
    # Independent integration in conformal null coordinates: dU=du/B².
    # B(u) and U(u) are evaluated via the transfer from the left.
    h,w=leggauss(N)
    h,w=(h+1)/8,w/8
    A=(1.,0.,0.,1.)
    pairs=[]
    for x in p:
        b,D,_,_=product(mat(x,h),A)
        assert min(b)>0
        pairs.append((b,D/b))
        A=product(mat(x,.25),A)
    U=A[1]/A[0]
    return 6*sum(w@(b*b*r*(U-r)/U) for b,r in pairs)
def theory():
    H=np.full_like(profiles,.25)
    F,B,P=observables(profiles,H)
    I=16/3+4*log(3)
    print('I %.12f'%I)
    print('id F B exit_slope post_ruler weighted_floor interior_floor delta_c')
    for i,p in enumerate(profiles):
        val=quad(p,48)
        assert abs(val-F[i])<1e-8 and abs(quad(p,24)-val)<1e-10
        if i<3:assert abs(F[i]-const(p[0]))<1e-11
        x=np.arange(5)/4
        floor=np.diff(2*x**3/3-x**4+2*x**5/5)@(p**2)
        J=2*(sum(p[1:3])/4)**2/I
        assert F[i]-1>=floor-1e-13 and floor>=J-1e-13
        print(i,*['%.12f'%y for y in [F[i],B[i],P[i],np.sqrt(B[i]*(B[i]+.25*P[i])),floor,J,slope*d*np.sqrt(2)*sum(p)/4]])
    assert abs(F[3]-F[4])<1e-12 and abs(B[3]-B[4])>.02
    assert abs(F[1]-F[2])<1e-12
    for n in [16,64,256,1024]:
        a=(np.arange(1,n+1)*pi)**2
        f=1+6*np.sum(.36/(a*(a-.36)))
        bound=2*.36/(pi**4*(1-.36/pi**2)*n**3)
        assert 0<=F[1]-f<=bound
        print('spectral',n,'error %.5e ceiling %.5e'%(F[1]-f,bound))
    return F,B,P
def geometry(auto,cross,ref):
    # flat before/after. Recovers effective transverse width in count units.
    return np.sqrt((np.sqrt(auto)-np.sqrt(cross))/np.sqrt(ref))
def simulate(F,B,P):
    rng=np.random.default_rng(37422)
    trials=2048
    print('mean n case attempts invalid time F_pred width_pred width_read F_real_count count_to_forecast')
    for mu in (10**8,10**11,10**14):
        for n in (16,32,64):
            for i,p in enumerate(profiles):
                x=np.repeat(p,n//4)
                N=rng.poisson(mu*(T/n)**4*const(x/n),(trials,n))
                ref=rng.poisson(mu,trials)
                C=slope*d*np.sqrt(2)*np.r_[0,np.cumsum(p)]/4
                data=C+rng.normal(0,1e-10,(trials,5))
                # Forecast is a function of quarter contrasts and local durations only.
                with np.errstate(all='ignore'):
                    spans=(N/ref[:,None])**.25
                    tau=spans.sum(axis=1)
                    cells=spans.reshape(trials,4,-1).sum(axis=2)
                    r=cells/tau[:,None]
                    freq=np.diff(data,axis=1)/(slope*d*np.sqrt(2)*r)
                    f,b,g=observables(freq,r)
                    w=np.sqrt(b*(b+.25*g))
                    target=np.sqrt(B[i]*(B[i]+.25*P[i]))
                    full=rng.poisson(mu*T**4*F[i],trials)
                    # Pre/post auto and cross windows. The observer is given equal
                    # durations by protocol, not the value of the separation.
                    geom=[]
                    for scale in [1.,target]:
                        auto=rng.poisson(mu*(T*.25)**4,trials)
                        cross=rng.poisson(mu*T**4*(.25**2-(.125*scale)**2)**2,trials)
                        geom.append(geometry(auto,cross,ref))
                    read=geom[1]/geom[0]
                    valid=(N.min(axis=1)>0)&np.isfinite(tau+f+w+read)&(ref>0)&(full>0)
                    tests=[tau/T,f/F[i],w/target,read/target,full/(ref*T**4*F[i]),full/(ref*tau**4*f)]
                    scores=[np.sum(valid&(abs(q-1)<tol)) for q,tol in zip(tests,[.001]+[.005]*5)]
                    print(mu,n,i,trials,sum(~valid),*scores)
                    if mu==10**14 and n==32:assert min(scores)>.99*trials
if __name__=='__main__':simulate(*theory())
