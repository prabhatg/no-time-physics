"""Conditional optical clock, echo and same-grid inverse. See returnplan.md."""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
rng=np.random.default_rng(364769)
n=32
t=np.arange(n+1)/n
u,w=roots_legendre(10)
u=(u+1)/2
w=w/2
x=t[:-1,None]+u/n
i,j=np.tril_indices(n+1,-1)
d=t[i]-t[j]
def H(a):
    # integrate piecewise linear interpolant using cumulative moments
    r=(a[:,:-1,None]*(1-u)+a[:,1:,None]*u)**4
    def integral(k):
        p=np.cumsum((r*x**k)@w/n,axis=1)
        p=np.column_stack([p[:,0]*0,p])
        return p[:,i]-p[:,j]
    z=6*((t[i]+t[j])*integral(1)-integral(2)-t[i]*t[j]*integral(0))/d**3
    assert np.min(z)>0
    return a[:,i]*a[:,j]/np.sqrt(z)
def physical(p):
    a=lambda t:(1+t)**p
    q=a(t[j,None]+d[:,None]*u)**4@(6*w*u*(1-u))
    h=a(t[i])*a(t[j])/np.sqrt(q)
    b=0
    for v in (u/2,1-u/2):
        b+=16*(a(t[:-1,None]+v/n)**4@(w*np.minimum(v,1-v)**3))
    return h,b
def response(fac,p,m,k,r):
    V=r*2*p*(p-1)/(1+t)**2
    K=np.zeros((len(fac),n+1,n+1))
    K[:,i,j]=fac*d*np.sinc(k*d/np.pi)/n
    y=np.zeros_like(K[:,0])
    for h in range(1,n+1):
        y[:,h]=(K[:,h,:h]*(t[:h]**m-y[:,:h]*V[:h])).sum(axis=1)
    val=solve_ivp(lambda x,y:[y[1],x**m-(k*k+r*2*p*(p-1)/(1+x)**2)*y[0]],
          (0,1),[0,0],rtol=1.e-12,atol=1.e-15,method='DOP853').y[0,-1]
    return y[:,-1],val
def summary(tag,x):
    print(tag,'bias var q99_abs',*('%.9g'%v for v in [x.mean(),x.var(ddof=1),np.quantile(abs(x),.99)]))
for p in (1,2):
    h,b=physical(p)
    for N in (10**9,10**12):
        M=1024
        C=rng.poisson(b*N/n**4,size=(M,n))
        X=C**.25
        F=(3*X[:,0]-X[:,1])/2
        L=(3*X[:,-1]-X[:,-2])/2
        assert (C>0).all() and min(F.min(),L.min())>0
        a=np.column_stack([F,(X[:,1:]+X[:,:-1])/2,L])
        hh=H(a)
        e=hh[:,-n]/h[-n]-1
        z=h[-n]/hh[:,-n]-1
        time=(2**(p+1)-1)/(p+1)
        radar=(1.5**(p+1)-1)/(2*(p+1)*time)
        T=X.mean(1)/F/time-1
        R=X[:,:n//2].sum(1)/X.sum(1)/2/radar-1
        print('p N H time radar',p,N,*('%.10g'%v for v in [h[-n],time,radar]))
        for name,arr in zip(['relative_H','corrected_ray','duration','radar'],[e,z,T,R]):summary(name,arr)
        # rows oracle, bare, all count samples
        factors=np.vstack([h*0+1,h,h/hh])
        errs=[e,z,T,R]
        loss=np.zeros(M+2)
        for m,k in ((6,0),(8,4)):
            for r in (0,1):
                y,val=response(factors,p,m,k,r)
                rel=y/y[0]-1
                print('m k R bare_err oracle_grid_drift count_vs_continuum_mean',m,k,r,
                      *('%.9g'%v for v in [rel[1],y[0]/val-1,y[2:].mean()/val-1]))
                summary('count_grid_err',rel[2:])
                errs.append(rel[2:])
                loss+=(rel/.01)**2
        passed=(np.abs(errs).max(0)<.01).sum()
        print('loss oracle bare mean_count plus64','%.7g %.7g %.7g %.7g'%(loss[0],loss[1],loss[2:].mean(),loss[2:].mean()+64),'joint pass',passed,M)
        # two-sided 99% exact binomial interval for the joint event
        from scipy.stats import binomtest
        ci=binomtest(passed,M).proportion_ci(.99)
        print('99pct joint pass interval %.8f %.8f'%(ci.low,ci.high))
