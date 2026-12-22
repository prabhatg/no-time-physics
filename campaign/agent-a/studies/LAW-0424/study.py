from circuit import *
from scipy.stats import norm as gauss
from scipy.optimize import brentq
from math import ceil
def design(t,r=.005,sd=.01):
    a,b=t
    n=len(a)
    D=norm(b-a)
    d=D/n**.5
    gap=D-2*r*n**.5
    def samples(z):return ceil((z*sd/gap)**2) if gap>0 else 'none'
    print('rms D information KL',fmt(d,D,(D/sd)**2,.5*(D/sd)**2))
    print('nominal_error worst_error nNP nmid',fmt(gauss.sf(.5*D/sd),gauss.sf(.5*gap/sd)),samples(gauss.ppf(.95)+gauss.ppf(.9)),samples(2*gauss.ppf(.95)))
    # Fully common additive I,Q noise across bins, independent across sweeps.
    for rho in (.25,1.):
        eff=sd*(1-rho+rho*abs(np.sum(b-a))**2/D**2)**.5
        print('correlation sd worst_mid_error',fmt(rho,eff,gauss.sf(.5*gap/eff)))
    return d
def stress(name,t,s):
    u,v=[projection(x,t) for x in s]
    print(name,'proj0 proj1 size power',fmt(u,v,gauss.cdf(u/.01),gauss.cdf(v/.01)))
def run(l,tee):
    p=line(l)
    tau,fit=delayfit(p)
    q=np.linalg.svdvals(p)[:,0].max()
    print('line tee tau q max_return max_nonreciprocity',l,tee,fmt(tau,q,np.max(abs(p[:,[0,1],[0,1]])),max(abs(p[:,0,1]-p[:,1,0]))))
    print('fit_error_S21 min_max_abs_S21',fmt(rms(p[:,1,0]-fit[:,1,0]),min(abs(p[:,1,0])),max(abs(p[:,1,0]))))
    assert q<.9
    for b in [0,1]:assert np.linalg.svdvals(star(b,tee)).max()<1+1e-12
    off,on=zip(*(pair(p,b,tee) for b in (0,1)))
    both=[transfer(p,b,tee,sign=-1,dual=True) for b in (0,1)]
    for lab,z in [('off',off),('both',both),('on',on)]:
        h=z[1]-z[0]
        if lab=="on":print(lab,'max rms11 rms12 rms21 rms22',fmt(np.max(abs(h)),*[rms(v) for v in h.transpose(1,2,0).reshape(4,-1)]))
        if lab!="on":assert np.max(abs(h))<1e-12
    t=[(b-a)[:,1,0] for b,a in zip(on,off)]
    d=design(t)
    print('component_delta for .005 and 5pct',fmt(.005*.19/2,(d/2-gauss.ppf(.95)*.01/N**.5)*.19/2))
    print('reverse_rms',fmt(rms((on[1]-on[0])[:,0,1])))
    for width in (1,11,51,101):
        i=slice(100-width//2,101+width//2)
        print('bins',width)
        design([v[i] for v in t])
    for desc,kw in [('phase5',dict(phase=5)),('phase30',dict(phase=30)),('phase90',dict(phase=90)),('all2ps',dict(delay=2)),('all10ps',dict(delay=10)),('extra_loss1pct',dict(loss=.01)),('extra_loss5pct',dict(loss=.05))]:
        stress(desc,t,[signal(p,b,tee,**kw) for b in [0,1]])
    for g in (.9,1.1):
        stress('on_gain'+str(g),t,[(g*y-x)[:,1,0] for x,y in zip(off,on)])
    for dt in (5,20,50):
        stress('on_reference_ps'+str(dt),t,[(np.exp(-W*dt/1000)*y[:,1,0]-x[:,1,0]) for x,y in zip(off,on)])
    stress('fit_only',templates(fit,tee),t)
    if tee:stress('omit_junction',templates(p,False),t)
    for dt in (.5,1,2,4,10,20):
        e=np.zeros(14)
        e[0]=dt
        y=transfer(p,1,tee,delay=e)-transfer(p,0,tee,delay=e)
        print('passive_ps max rms11 rms12 rms21 rms22 norm',fmt(dt,np.max(abs(y)),*[rms(v) for v in y.transpose(1,2,0).reshape(4,-1)],norm(y)))
    # Uniform rectangular discrete projection near seven fitted delays.
    unit=np.exp(7*W*tau)
    r=np.mean(abs(p[:,1,0]))
    for z in (off,on):
        print('gated normalized both wirings RE IM',fmt(*(v for a in z for v in [np.mean(a[:,1,0]*unit).real/r**7,np.mean(a[:,1,0]*unit).imag/r**7])))
    # exact ambiguity in the scalar decision under delay of the on trace alone
    for b in [0,1]:
        def score(ps):return projection(np.exp(-W*ps/1000)*on[b][:,1,0]-off[b][:,1,0],t)
        grid=np.arange(-500,501)
        roots=[brentq(score,x,x+1) for x in grid[:-1] if score(x)*score(x+1)<0]
        print('nearest_on_delay_boundary_ps',b,fmt(min(roots,key=abs)) if roots else 'none_in_grid')
if __name__=='__main__':
    for l in (100,200):
        for tee in (False,True):run(l,tee)
