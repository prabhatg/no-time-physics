"""Conditional Poisson geometry with exact nested counts. No field solver."""
import numpy as np

REP=4096
SEED=358894
def probabilities(T,r,h=.52):
    # Only the generator receives coordinates.
    assert .025+T<h-r and h+r<.77 and .77+T<1
    u=(h*h-r*r)**2
    v=((1-h)**2-r*r)**2
    z=T**4
    return np.array([z,u-z,z,v-z,1-u-v])

def read(hist):
    # Frequencies of the two clock intervals, lower and upper fringe intervals.
    y=hist/hist.sum(axis=1)[:,None]
    z,w,u,v=y[:,0],y[:,2],y[:,0]+y[:,1],y[:,2]+y[:,3]
    T=z**.25
    T2=w**.25
    h=(1+np.sqrt(u)-np.sqrt(v))/2
    r2=h*h-np.sqrt(u)
    r=np.sqrt(np.maximum(r2,0.))
    r[(r2<=0)|(u<=0)|(v<=0)]=np.nan
    chi=(T/r)**2
    chi[z<=0]=np.nan
    T[T<=0]=np.nan
    T2[T2<=0]=np.nan
    return np.array([T,T2,r,chi]),h

def covariance(p):
    # Unit-count delta covariance of log readings.
    z,_,w,_,_=p
    u,v=p[0]+p[1],p[2]+p[3]
    h=(1+np.sqrt(u)-np.sqrt(v))/2
    r2=h*h-np.sqrt(u)
    a=(h-1)/(4*r2*np.sqrt(u))
    b=-h/(4*r2*np.sqrt(v))
    J=np.array([[1/(4*z),0,0,0,0],[0,0,1/(4*w),0,0],
                [a,a,b,b,0]])
    J=np.vstack([J,2*(J[0]-J[2])])
    return J@(np.diag(p)-np.outer(p,p))@J.T

def fmt(y):
    return ' '.join('%.7g'%x for x in np.ravel(y))
def report(test):
    n=len(test);k=np.count_nonzero(test);s=k/n;z=1.959963984540054
    a=s+z*z/(2*n);b=z*np.sqrt((s*(1-s)+z*z/(4*n))/n)
    return '%d '%k+fmt(np.array([a-b,a+b])/(1+z*z/n))
def wrap(x):
    return x-np.floor(x+.5)
def phases(y,h,yt,ys):
    T,T2,r,chi=y
    b=-wrap(yt-h/T)*T/r
    a=-wrap(ys)*r/T
    ratio=chi*(1-a*a)/(1-b*b)
    valid=(np.abs(b)<1)&(np.abs(a)<1)
    return a,b,np.where(valid,ratio,np.nan)
def attack(y,h,N,rng):
    # Matched noise for all alternatives.
    nt,ns=rng.standard_normal((2,REP))*.003
    base=wrap(.52/.22+nt)
    alt=wrap(.52/.22-.4+nt)
    alias=wrap(.52/.22+.6+nt)
    assert np.max(abs(alt-alias))<1e-12
    drift=wrap(-.2+ns)
    print('phase case corrected_ratio_rms bad pass95 detect95')
    for lab,B,A,yt,ys in [('null',0.,0.,base,wrap(ns)),('drift',.4,.2,alt,drift),('alias',-.6,.2,alias,drift)]:
        a,b,chi=phases(y,h,yt,ys)
        true=(1-A*A)/(1-B*B)
        e=np.nan_to_num(chi/true-1,nan=1.)
        detected=np.maximum(abs(a),abs(b))>.1
        print(lab,fmt(np.sqrt(np.mean(e**2))),np.isnan(chi).sum(),report(abs(e)<=.05),report(detected))
        if N==2**24:
            if lab=='drift':
                assert (abs(e)<=.05).mean()>=.90 and detected.mean()>=.80
            if lab=='null':
                assert detected.mean()<=.05

def main():
    rng=np.random.default_rng(SEED)
    print('seed trials',SEED,REP)
    for r in (.22,.24):
        T=.22
        p=probabilities(T,r)
        target=np.array([T,T,r,(T/r)**2])
        assert np.max(abs(read(p[None,:])[0][:,0]-target))<1.e-13
        V=covariance(p)
        print('r, probs, asymptotic corr(T,r)',r,fmt(p),fmt(V[0,2]/np.sqrt(V[0,0]*V[2,2])))
        for N in [2**12,2**16,2**20,2**24]:
            hist=rng.multinomial(N,p,REP)
            y,h=read(hist)
            err=np.nan_to_num(y/target[:,None]-1,nan=1.)
            rms=np.sqrt((err**2).mean(axis=1))
            pred=np.sqrt(np.diag(V)/N)
            print('N case meanerr rms predSD missing passes lo hi',N)
            passed=abs(err)<=.05
            for i,lab in enumerate(['T','T2','r','chi']):
                print(lab,fmt([err[i].mean(),rms[i],pred[i]]),np.isnan(y[i]).sum(),report(passed[i]))
            reject=abs(y[3]-1)>.05
            print('reject equality',report(reject),'corr T r',fmt(np.corrcoef(err[0],err[2])[0,1]))
            if N==2**20:
                assert np.max(abs(err.std(axis=1)/pred-1))<.08
                if r==.22:
                    assert min(passed.mean(axis=1))>=.90
                else:
                    assert reject.mean()>=.8
            if N==2**12 and r==.22: assert passed[-1].mean()<.90
            if r==.22:
                budget(y,N)
                attack(y,h,N,rng)
                spatial_only(hist,y,N)
    # geometry rescaling can preserve laws at different absolute frequencies
    for factor in [.5,1.,2.]:
        intensity=factor**-4
        assert intensity*factor**4==1
        print('host ratio intensity relative s',fmt([factor,intensity,1/factor**2]))


def spatial_only(hist,y,N):
    # Exploratory extra mark, conditional on all original counts
    rng=np.random.default_rng(358896+N)
    little=rng.binomial(hist[:,0],1/16)
    f=(little/np.maximum(1,hist[:,0]))**.25
    T,_,r,chi=y
    nfull,nhalf=rng.normal(0,.003,size=(2,REP))
    full=wrap(nfull-.45)
    assert max(abs(full-wrap(nfull+.55)))<1.e-12
    print('spatial-only N a half-empty branch-good95 raw-rms fixed-rms fixed-pass95')
    for a in [.45,-.55]:
        mid=wrap(nhalf-a/2)
        branches=np.array([-1.,0.,1.])[:,None]
        pred=full[None,:]+branches
        best=np.argmin(abs(wrap(mid[None,:]-f[None,:]*pred)),axis=0)
        dy=full+branches[best,0]
        valid=(f>0)&(f<1)
        raw=chi-(full**2)
        fixed=chi-(dy**2)
        fixed[~valid]=np.nan
        goal=1-a*a
        e=np.nan_to_num(fixed/goal-1,nan=1.)
        err=np.nan_to_num(raw/goal-1,nan=1.)
        print('only',N,a,(little==0).sum(),report((abs(dy+a)<.5)&valid),
              fmt(np.sqrt([np.mean(err**2),np.mean(e**2)])),report(abs(e)<=.05))

        allowed=abs(pred)<T/r
        mask=np.where(allowed,abs(wrap(mid[None,:]-f[None,:]*pred)),np.inf)
        best=np.argmin(mask,axis=0)
        dy=full+branches[best,0]
        usable=valid&allowed.any(axis=0)
        revised=chi-dy**2
        revised[~usable]=np.nan
        err=np.nan_to_num(revised/goal-1,nan=1.)
        print('space-prior',N,a,(~usable).sum(),report((abs(dy+a)<.5)&usable),
              fmt(np.sqrt(np.mean(err**2))),report(abs(err)<=.05))

def budget(y,N):
    # Exploratory after the protocol's absolute matrix tolerances were known.
    k=.25
    v=(781/840-np.pi/30)/(np.e*45)
    l,u=np.sort(np.roots([1.,-((1+k*k)*(1+v)+1-2*k),v]))
    R=(1-(1+k*k)*l)/(u-l)
    S=1+k*k-R
    w=2+R*R+R*S+S*S
    norm=1+w/2+np.sqrt(w*w+4*w)/2
    x=y[-1]
    # Compare nominal C(-4) with C(-4*x) if the actual excitation misses the target.
    dr=lambda z: 4*z*abs(x-1)/((z+4)*(z+4*x))
    low=norm*np.minimum(dr(16.),dr(64.))
    high=norm*dr(np.clip(4*np.sqrt(x),16.,64.))
    print('budget N Bnorm lower-rms upper-rms tol certified-within certainly-out')
    for tol in [.0001,.001]:
        print(N,fmt([norm,np.sqrt(np.mean(low**2)),np.sqrt(np.mean(high**2)),tol]),
              (high<=tol).sum(),(low>tol).sum())

if __name__=='__main__':main()
