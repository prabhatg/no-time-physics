"""Five independent count readers. Confidence boxes include all phase wraps."""
import numpy as np
from scipy.special import betaincinv

seed, trials = 359814, 2048
lat, eps, width = .00025, .001, .001

def wrap(x):
    return x-np.floor(x+.5)

def intervals(k,n):
    # 8 marginals, two tails each. Replace unused Beta arguments at the endpoints.
    a=.05/16
    lo=betaincinv(np.maximum(k,1),n-k+1,a)
    hi=betaincinv(k+1,np.maximum(n-k,1),1-a)
    return np.where(k==0,0,lo),np.where(k==n,1,hi)

def radius(u,v):
    h=(1+np.sqrt(u)-np.sqrt(v))/2
    return np.sqrt(np.maximum(h*h-np.sqrt(u),0))

def box(k,n):
    clocks=(k[:2]/n)**.25
    rulers=radius(k[2::2]/n,k[3::2]/n)
    l,u=intervals(k,n)
    al,tl=l[:2]**.25
    au,tu=u[:2]**.25
    hl=(1+np.sqrt(l[2::2])-np.sqrt(u[3::2]))/2
    hu=(1+np.sqrt(u[2::2])-np.sqrt(l[3::2]))/2
    rl=radius(u[2::2],u[3::2])
    ru=radius(l[2::2],l[3::2])
    return clocks,rulers,(al,au,tl,tu,hl,hu,rl,ru)

def enclose(bounds,f):
    al,au,tl,tu,hl,hu,rl,ru=bounds
    valid=(tl>0)&(al>0)&(rl>0).all(axis=0)
    safe=np.where(tl>0,tl,1.)
    # f+k=(h+lag-r*b)/t+error. All possible integer wraps in these trials.
    mn=(hl-lat-ru)/tu-eps-f
    mx=(hu+lat+ru)/safe+eps-f
    assert np.all(hl-lat-ru>0)
    j0,j1=int(np.floor(mn.min())),int(np.ceil(mx.max()))
    left=np.full_like(f,np.inf)
    right=np.full_like(f,-np.inf)
    count=np.zeros_like(f,int)
    for j in range(j0,j1+1):
        g=f+j
        a=hl-lat-np.maximum(tl*(g+eps),tu*(g+eps))
        b=hu+lat-np.minimum(tl*(g-eps),tu*(g-eps))
        small=np.maximum(-1,np.minimum(a/np.where(rl>0,rl,1.),a/ru))
        big=np.minimum(1,np.maximum(b/np.where(rl>0,rl,1.),b/ru))
        ok=small<=big
        left=np.where(ok,np.minimum(left,small),left)
        right=np.where(ok,np.maximum(right,big),right)
        count+=ok
    valid&=(count>0).all(axis=0)
    low2=(np.maximum(np.maximum(left,-right),0)**2).sum(axis=0)
    high2=(np.maximum(left**2,right**2)).sum(axis=0)
    valid&=low2<1
    EL=2*al/tu*np.sqrt(np.maximum(0,1-high2))
    EU=2*au/safe*np.sqrt(np.maximum(0,1-low2))
    return np.where(valid,EL,0.),np.where(valid,EU,np.inf),~valid,(count>1).any(axis=0)

def summary(L,U):
    return np.count_nonzero((L>=1.98)&(U<=2.02)),np.count_nonzero((L>2.02)|(U<1.98))

def main():
    rng=np.random.default_rng(seed)
    T,h,r=.22,.5,.085
    p=(h*h-r*r)**2
    print('seed trials',seed,trials)
    print('N rms_reference rms_pump rms_radius_all_axes')
    print(' slope hidden_E bad_box missing multiple_wrap carrier_in carrier_out packet_in packet_out undecided')
    for power in range(18,29,2):
        n=2**power
        k=np.vstack((rng.binomial(n,T**4,(2,trials)),
                     rng.multinomial(n,[p,p,1-2*p],(3,trials))[:,:,:2].transpose(0,2,1).reshape(6,-1)))
        clocks,rulers,bounds=box(k,n)
        rms=np.sqrt(np.mean((clocks/T-1)**2,axis=1))
        print(n,*('%.8f'%x for x in [*rms,np.sqrt(np.mean((rulers/r-1)**2))]))
        delta=rng.uniform(-lat,lat,(3,trials))
        err=rng.uniform(-eps,eps,(3,trials))
        for s in [0.,.1,.2]:
            E=2*np.sqrt(1-s*s)
            slopes=np.array([0,0,s])[:,None]
            f=wrap((h+delta-r*slopes)/T+err)
            L,U,bad,multi=enclose(bounds,f)
            i,o=summary((1-width)*L,(1+width)*U)
            print(' %.2f %.8f'%(s,E),np.count_nonzero((L>E)|(U<E)),bad.sum(),multi.sum(),
                  *summary(L,U),i,o,trials-i-o)
    # Shift the time at which the third probe actually samples the phase.
    assert abs(wrap((h+.2*r-.2*r)/T)-wrap(h/T))<1e-13
    print('hidden slope .20 unmetered latency %.6f gives identical phase'%(.2*r))
    print('scale factor 1.02 at fixed counts and clock marks, uncalibrated energy %.8f'%(2/1.02))

if __name__=='__main__':
    main()
