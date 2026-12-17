import numpy as np
from scipy.stats import poisson
from scipy.signal import fftconvolve
from modal import batches
L=8
w,g=np.concatenate([np.stack([a,b],axis=-1).reshape(-1,2) for _,a,b in batches(L)]).T
g=g[w>0]
w=w[w>0]
for test,mu in [('kick',g/(2*w)),('reverse',g*(1-np.cos(w))/w)]:
    print(test,'mean %.10f variance %.10f mu %.10f'%(mu@w,mu@w**2,mu.sum()))
    assert abs(mu@w-(4.5 if test=='kick' else 12.2582406011))<1e-8
    probs=poisson.pmf(np.arange(65),mu.sum())
    assert poisson.sf(64,mu.sum())<1e-14
    B=np.array([4,8,16,32])
    for size in [128,1024]:
        tails=[]
        for up in (False,True):
            ix=np.ceil(w*size+1e-8) if up else np.floor(w*size-1e-8)
            p=np.bincount(ix.astype(int),weights=mu/mu.sum())
            S=np.zeros(4)
            y=np.array([1.])
            for a in probs:
                S+=a*y.cumsum()[np.minimum(len(y)-1,B*size)]
                y=fftconvolve(y,p)[:size*32+1]
            tails.append(1-S)
        for b,l,u in zip(B,*tails):
            print('step 1/%d B %d %.10g %.10g'%(size,b,l-1e-11,u+1e-11))
        if size==1024:assert max(tails[1]-tails[0])<.02
