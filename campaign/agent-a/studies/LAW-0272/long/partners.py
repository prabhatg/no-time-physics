import numpy as np
import sys
sys.path.insert(0,'../response')
from projection import grid
from scipy.stats import beta
def rep(*a):
    print(*[f'{x:.7g}' if isinstance(x,float) else x for x in a])
def test(n,L,tag):
    k,uv=grid(n,L)
    p=k[1,0,0]
    # fix one first-shell direction by cubic rotations
    b=np.roll(k,-1,axis=0)
    I=(p+k)**2-b*b
    rep(tag,'p qmin1 qmin2 kMax Imax',p,.25/p,1/p,k.max(),I.max())
    for mass in (1,2):
        d=np.sqrt(mass**2+b*b)-p-k
        rep('radial threshold',mass,'min signed deficit, nearest absolute, |gap|<.01, count above invariant threshold, count in safe UV band',
            d.min(),abs(d).min(),sum((abs(d)<.01).ravel()),(I>=mass**2).sum(),((I>=mass**2)&~uv).sum())
    a=np.loadtxt(tag+'.data')
    assert np.all(a[:,2]<.05)
    for start in (640,4800):
        r=a[a[:,0]>=start]
        assert np.array_equal(r[:,6],r[:,11])
        g=np.diff(r[:,11])
        hit=g>0
        for idx,h in [(12,1.25),(13,5.)]:
            x=np.diff(r[:,idx])
            def score(x):return np.minimum(np.maximum(x[hit],0)/h,g[hit]).sum()/g[hit].sum()
            shifts=[score(np.roll(x,j)) for j in range(1,len(x))]
            rep(start,h,'gains/all coincident full mean(dE|gain) mean(dE|loss) coverage shifted10/50/90',
                hit.sum(),len(hit),(x[hit]>0).sum(),(x[hit]>=h*g[hit]).sum(),x[hit].mean(),x[~hit].mean(),score(x),*np.quantile(shifts,[.1,.5,.9]))
    rep('last J,Jall min5all,last5all, #belowAll',*r[-1,3:5],min(np.convolve(r[:,4],np.ones(5)/5,'valid')),r[-5:,4].mean(),(r[:,4]<.1745715662).sum())
for args in [(56,32,'third'),(64,36,'bigger')]:test(*args)
j=np.array([np.loadtxt(t+'.data')[-5:,3].mean() for t in ['finer','second','third']])
rep('mean sd',j.mean(),j.std(ddof=1))
for a in [1,.5]:
    for k in (1,0):
        rep('beta prior hits mean and 90%',a,k,(k+a)/(3+2*a),*beta.ppf([.05,.95],k+a,3-k+a))
