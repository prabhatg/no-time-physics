"""Condition on archived LAW-0397 target and reanalyse the three global settings.
All binary strings in global.txt follow the Zenodo bit convention.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import logsumexp, comb, ndtri
from numpy.polynomial.legendre import leggauss
from scipy.stats import binom

b=np.array(json.loads(Path("target.json").read_text())["allbond"])
assert np.max(abs(b-b[::-1]))<1e-7
b=(b+b[::-1])/2
data=np.loadtxt('global.txt',dtype=np.int64)
assert data.shape==(3,200)
v=1-2*((data[:,:,None]>>np.arange(51))%2)
X=v[:,:,:-1]*v[:,:,1:]/4
w=b-(b@b)/sum(b)
assert abs(w@b)<1e-11
tr=X[:,::2]
te=X[:,1::2]
obs=tr.mean(1).sum(0)
out=te.mean(1).sum(0)
# Scalar bonds in the target are negative. Their output must attenuate under state-independent XOR.
# Proxy likelihood from three independent axes, conservative common per-bond variance ceiling.
sigma=np.sqrt(3/16/100)

def prior(n,cap):
    if cap==0:return np.array([1.]),np.array([1.])
    x,q=leggauss(n)
    return 1-cap*(x+1),q/2 # 1-2p uniformly from 1-2cap to 1

def scan(n,cap,cross,both=False,detail=False):
    # Independent singleton flips p_i, independent pair bursts c_i on bond i.
    # Each event flips both affected bits; multiple events compose by XOR.
    # Bond i gain (1-2p_i)(1-2p_{i+1})(1-2c_{i-1})(1-2c_{i+1}).
    # Contract the likelihood chain from left to right. At step i the state is
    # (p_i,c_{i-1},c_i). Every rate prior is normalized.
    f,p=prior(n,cap/3 if cross else cap)
    e,q=prior(n,cap/3 if cross else 0)
    unit=np.ones(1)
    alpha=np.einsum('i,j,k->ijk',p,unit,q)
    ll=0.
    yy=[obs,out] if both else [obs]
    cache=[]
    for i in range(50):
        prev=unit if i==0 else e
        nxt,prob=(unit,unit) if i==49 else (e,q)
        x=np.outer(f,prev).ravel()
        y=np.outer(f,nxt).ravel()
        mu=b[i]*np.outer(x,y)
        L=sum(-.5*((a[i]-mu)/sigma)**2 for a in yy)
        l0=np.max(L)
        W=np.exp(L-l0)*np.outer(p,prob).ravel()[None,:]
        A=alpha.reshape(len(x),len(e))
        next_alpha=(W.T@A).reshape(len(f),len(nxt),len(e)).transpose(0,2,1)
        c=next_alpha.sum()
        ll+=np.log(c)+l0
        if detail:cache.append((A,W,mu,alpha.shape))
        alpha=next_alpha/c
    if not detail:return ll
    # Backward messages give posterior means under the same training likelihood.
    h=np.ones_like(alpha)
    singleton=[]; burst=[]; fitted=[]
    for i in range(49,-1,-1):
        A,W,mu,shape=cache[i]
        B=h.transpose(0,2,1).reshape(W.shape[1],len(e))
        score=(A@B.T)*W
        fitted.append((mu*score).sum()/score.sum())
        h=W@B
        weight=(h*A).reshape(shape)
        weight/=weight.sum()
        singleton.append(weight.sum(axis=(1,2))@(1-f)/2)
        burst.append(weight.sum(axis=(0,1))@(1-e)/2)
        if i==49:
            last=(alpha.sum(axis=(1,2))@(1-f))/2
        h=(h/h.sum()).reshape(shape)
    return ll,np.r_[singleton[::-1],last],np.array(burst[::-1]),np.array(fitted[::-1])
def aggregate(Y,r):
    z=Y@r
    return z.mean(1).sum(),np.linalg.norm(z.std(1,ddof=1))/np.sqrt(z.shape[1])

def posterior(cap,cross,n):
    L,p,q,f=scan(n,cap,cross,detail=True)
    V=scan(n,cap,cross,both=True)-L
    return np.array([L,V,p.min(),p.mean(),p.max(),q.mean(),f.sum(),f@w])

def count_posterior(n,initial):
    # Exact aggregate count likelihood from App. D3-D7. No shot grouping constants.
    f,fw=prior(n,.1)
    dep=(1-f[:,None])/2
    decay=(1-f[None,:])/2
    q_up=1-dep/2-decay
    q_down=dep/2
    I=(51+v[2].sum(axis=1))//2
    # P(T=k) for T=Bin(initial,q_up)+Bin(51-initial,q_down).
    js=np.arange(initial+1)
    A=binom.pmf(js[None,None,:],initial,q_up[:,:,None])
    ll=np.zeros((n,n))
    lv=np.zeros_like(ll)
    for k in np.unique(I):
        B=binom.pmf(k-js[None,None,:],51-initial,q_down[:,:,None])
        lp=np.log(np.sum(A*B,axis=2))
        ll+=sum(I[::2]==k)*lp
        lv+=sum(I[1::2]==k)*lp
    l=ll+np.log(np.outer(fw,fw))
    norm=logsumexp(l)
    post=np.exp(l-norm)
    sx=np.sqrt((1-3*dep/4)*(1-3*dep/4-decay))-dep/4
    sz=1-dep-decay
    scale=(2*sx**2+sz**2)/3
    def mom(a):
        m=(post*a).sum()
        return m,np.sqrt((post*(a-m)**2).sum())
    # E[sum of bonds] with pure input M0=(2*initial-51), endpoints m1+m51 omitted.
    # Endpoint omission changes it by at most p2*sz/2.
    base=b.sum()*scale+50*decay**2/4-(2*initial-51)*decay*sz/2
    return np.array([norm,logsumexp(l+lv)-norm,*mom(dep),*mom(decay),*mom(scale),*mom(base)])

def bmin(c):
    # Multiaffine gain map. For independent p_i in [0,c] all extrema occur at box corners.
    u=np.array([1,1-2*c]);state=np.zeros(2)
    for x in b*w:state=(state[:,None]+x*np.outer(u,u)).min(0)
    return min(state)

def report():
    print('aggregate (training, test) estimate SE individual95 / simultaneous95 (halfwidths)')
    for r in [np.ones(50),w]:
        print('target %.7f'%(b@r))
        for Y in [tr,te]:
            z,s=aggregate(Y,r)
            print('%.7f %.7f %.7f %.7f'%(z,s,ndtri(.975)*s,ndtri(.9875)*s))
    print('detection .001 arbitrary flip including state-dependent errors, absolute ceilings %.7f %.7f'%(.0015*len(b),.0015*abs(w).sum()))
    print('independent .001 and .10 most negative shape %.7f %.7f'%(bmin(.001),bmin(.10)))
    print('proxy lnZ training / prediction relative to ideal, posterior singleton min/mean/max, burst mean, posterior mean total and shape')
    null=posterior(0,False,1)
    for cap in [.001,.10]:
        for cross in (False,True):
            ans=posterior(cap,cross,16)
            low=posterior(cap,cross,12)
            assert max(abs(ans-low))<1e-6,max(abs(ans-low))
            ans[:2]-=null[:2]
            print(cap,cross,*(f'{x:.7f}' for x in ans))
    print('M train test mean and sample sd')
    for m in [v[2,::2].sum(1),v[2,1::2].sum(1)]:print('%.5f %.5f'%(m.mean(),m.std(ddof=1)))
    print('n_up logZ train/predict p1 sd p2 sd scalar gain sd approximate total sd')
    for initial in [25,26]:
        ans=count_posterior(112,initial)
        low=count_posterior(84,initial)
        assert max(abs(ans-low))<1e-6,max(abs(ans-low))
        print(initial,*(f'{x:.7f}' for x in ans))
    assert b.min()>-.651 and b.max()<-.297
    # D3-D7 attenuation bounds for a spin doublet with local bond data, including either pure partner.
    assert (3.9/3)*.297 > (3/4-.297)/2
    assert 0.64*.297>.1/2+.1**2/4
    ray=np.abs(np.r_[w,0]+np.r_[0,w]).sum()
    print('D3-D7 most pessimistic lower shape bound incl fluorescence %.7f'%(-.1*ray/4-.0015*abs(w).sum()))
    print('XY-only held-out shape %.7f SE %.7f'%aggregate(te[:2],w))
    # Exploratory. Select bonds on train data using only the reflection-symmetrized residual.
    h=np.maximum(0,b-(obs+obs[::-1])/2)
    a,e=aggregate(te,h)
    print('positive-part shape deficit vs arbitrary attenuation %.7f SE %.7f z %.5f'%(a-h@b,e,(a-h@b)/e))
if __name__=='__main__':report()
# Exploratory bounded-outcome test in held X,Y strings, allows the per-shot fluorescence cap.
A=abs(w).sum()/4
u=.001*abs(w).sum()
s=-(te[:2]@w).ravel()
assert (abs(s)<=A).all()
le=logsumexp(np.log1p((np.arange(100)[:,None]/100)*((s-u)/(A+u))).sum(axis=1))-np.log(100.)
print('XY bounded score lnE reciprocal %.7f %.7f'%(le,np.exp(-le)))
