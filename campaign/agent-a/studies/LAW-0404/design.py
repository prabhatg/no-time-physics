"""Conditional power only. No velocity residual, fit or evidence calculation."""
from hashlib import sha256
import numpy as np
from scipy.special import iv, kv, ndtr, roots_hermitenorm
from scipy.stats import norm
from scipy.optimize import brentq
from scipy.linalg import solve

d = np.genfromtxt('rc100.tsv',names=True,dtype=None,encoding='utf8',delimiter='\t').view(np.recarray)
assert len(set(d.id))==len(d)==100 and np.array_equal(d.index,np.arange(1,101))
order=np.argsort([sha256(('LAW-0404/'+i).encode()).hexdigest() for i in d.id])
test=np.zeros(100,bool)
test[order[:50]]=True
a0=299792.458*.0674*np.sqrt(.685)/(2*np.pi)
G=1.3271244e20/3.085677581491367e19/1e6
x=1.68
thin=x**3/2*(iv(0,x/2)*kv(0,x/2)-iv(1,x/2)*kv(1,x/2))
z=d.z
E=np.sqrt(.685+.315*(1+z)**3)
R=d.re_kpc
star=10**d.logstar
ratio=10**(.06-3.33*(np.log10(1+z)-.65)**2+.51*d.dlogsfr-.41*(d.logstar-10.7))
gas=star*ratio
y=thin*G*(star+gas)/R**2/a0
cond=(1-d.fdm)*d.vc_kms**2/R/a0
def width(x): return np.sqrt(np.log1p(x*x))
sr=width(d.e_re/R)
sv=width(d.e_vc/d.vc_kms)
ss=width(d.e_sigma/d.sigma_kms)
p=3.36*(d.sigma_kms/d.vc_kms)**2
ok=p<=1
def press(u):
    return .5*np.log1p(np.where(ok,p,0)*np.expm1(2*ss*u))
nodes,weights=roots_hermitenorm(96)
q=press(nodes[:,None])
mp=weights@q/np.sqrt(2*np.pi)
sp=np.sqrt(weights@((q-mp)**2)/np.sqrt(2*np.pi))
rest=np.sqrt(np.maximum(0,sv**2-sp**2))
def logV(Y,k,r):
    return .5*np.log(r*a0*Y/(-np.expm1(-np.sqrt(Y/k))))
def generate(seed,n,common=.10,scatter=.20,base=y,noise=1.,rho=0.):
    rng=np.random.default_rng(seed)
    for _ in range(n//1024):
        def draw(): return rng.standard_normal((1024,100))
        def mass():
            return common*rng.standard_normal((1024,1))+np.sqrt(scatter**2-common**2)*draw()
        s=mass()
        g=rho*s+np.sqrt(1-rho**2)*mass()
        r=np.exp(sr*draw())
        Y=base*((10**s+ratio*10**g)/(1+ratio))/r**2
        err=noise*(press(draw())-mp+rest*draw())
        yield (logV(Y,1,R*r)+err,logV(Y,E,R*r)+err)
def moments(**kw):
    means=np.zeros((2,100))
    cov=np.zeros((2,100,100))
    n=65536
    for pair in generate(404,n,**kw):
        for j,X in enumerate(pair):
            X=X-logV(y,1,R)
            means[j]+=X.sum(axis=0)
            cov[j]+=X.T@X
    means/=n
    return means[1]-means[0],(cov/n-means[:,:,None]*means[:,None,:]).mean(axis=0)
def solvepos(S,b): return solve(S,b,assume_a='pos')
def weight(S,b,mode='conditional',keep=np.ones(100,bool)):
    t=np.where(keep & (test if mode!='all' else True))[0]
    c=np.where(keep & (~test if mode=='conditional' else False))[0]
    T=np.eye(100)[t]
    if len(c): T[:,c]=-solvepos(S[np.ix_(c,c)],S[np.ix_(c,t)]).T
    w=T.T@solvepos(T@S@T.T,T@b)
    D=np.sqrt(w@S@w)
    assert np.isclose(D**2,w@b)
    if len(c): assert np.max(abs(w@S[:,c]))<1e-10
    return w/D,D
def power(D): return ndtr(D-norm.ppf(.975))+ndtr(-D-norm.ppf(.975))
def mc(w,seed):
    # Independent threshold calibration, null validation and alternative validation.
    def sample(s,j):
        return np.concatenate([(pair[j]-logV(y,1,R))@w for pair in generate(s,65536)])
    lo,hi=np.quantile(sample(seed,0),[.025,.975])
    def reject(a): return ((a<lo)|(a>hi)).mean()
    return np.array([reject(sample(seed+1,0)),reject(sample(seed+2,1))])
def fmt(v): return ' '.join('%.5f'%x for x in np.atleast_1d(v))
def dist(key,a):
    print(key,len(a),fmt(np.percentile(a,[0,10,25,50,75,90,100])))
if __name__=='__main__':
    print('a0, thin, p>1, pressure alone above quoted, Mb<Ms',fmt([a0,thin]),d.index[~ok],d.index[sp>sv],sum(d.logbar<d.logstar))
    print('quantity n min p10 p25 median p75 p90 max')
    gap=logV(y,E,R)-logV(y,1,R)
    b,S=moments()
    se=np.sqrt(np.diag(S))
    for k,a in [('z',z),('gas/star',ratio),('y',y),('cond',cond),('p',p),('pressure_width',sp[ok]),('quoted_width',sv),('logVgap',gap),('mean_gap',b),('total',se),('heldout_y',y[test]),('heldout_total',se[test])]: dist(k,a)
    for k,a in [('y',y),('conditioned',cond)]:
        for mask in [z<=1.2,z>1.2,np.ones(100,bool)]:
            print(k,'n,median,<.1,<1,>3,>10',sum(mask),fmt(np.median(a[mask])),*(sum(m[mask]) for m in [a<.1,a<1,a>3,a>10]))
    print('case | conditional D power | test alone D power | all D power')
    def report(key,b,S,mask=np.ones(100,bool)):
        out=[]
        for mode in ['conditional','test','all']:
            _,D=weight(S,b,mode,mask)
            out.extend([D,power(D)])
        print(key,fmt(out))
    report('primary',b,S)
    report('invertible',b,S,ok)
    w,D=weight(S,b)
    mcres=np.array([mc(w,4404+i*100) for i in range(4)])
    for r in mcres: print('independent size power',fmt(r))
    print('mean size power and replicate SE',fmt(mcres.mean(axis=0)),fmt(mcres.std(axis=0,ddof=1)/2))
    print('GATE', 'PASS' if min(power(D),mcres.mean(axis=0)[1])>=.9 else 'STOP')
    for k,kw in [('independent',dict(common=0.)),('shared15',dict(common=.15)),('shared20',dict(common=.20)),('rho.7',dict(rho=.7)),('scatter25',dict(scatter=.25)),('geom.5',dict(base=.5*y/thin)),('geom1',dict(base=y/thin)),('conditioned',dict(base=cond)),('idealV',dict(noise=0)),('idealMass',dict(scatter=0.,common=0.))]:
        report(k,*moments(**kw))
    with open('galaxies.tsv','w') as f:
        print('index id split z Re_kpc gas_star y y_cond p s_press s_v s_total gap mean_gap weight'.replace(' ','\t'),file=f)
        for i in range(100):
            print(i+1,d.id[i],'test' if test[i] else 'calibration',*fmt([z[i],R[i],ratio[i],y[i],cond[i],p[i],sp[i],sv[i],se[i],gap[i],b[i],w[i]]).split(),sep='\t',file=f)
