"""Exploratory separation of two simple prior predictive distributions, r=0."""
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
a=np.load('locked.npz')
def prob(m,ends):
    # CDF under the mirrored measurement kernel at all cell boundaries
    vals=[]
    for y in np.array_split(ends, max(len(ends)//128,1)):
        e=m[:,None]-y
        vals.extend(np.where(e>0,3.04/3.22*ndtr(-e/1.52),1-3.40/3.22*ndtr(e/1.70)).mean(axis=0))
    f=np.clip(np.diff([0,*vals,1]),0,None)
    assert abs(f.sum()-1)<1e-12
    return f
def best(p,q):
    # Randomize at the final bin to exhaust the size .05.
    order=np.argsort(-(q/np.maximum(p,1e-300)))
    P=np.cumsum(p[order])
    w=np.clip((.05-P+p[order])/np.maximum(p[order],1e-300),0,1)
    assert abs(w@p[order]-.05)<1e-10
    return w@q[order]
print('bin width, TV, balanced accuracy, max size-.05 power common null, split null')
for width in [.1,.025]:
    e=np.arange(145,212,width)
    p,q=[prob(a[name][:,0],e) for name in ['c','s']]
    tv=abs(q-p).sum()/2
    print('%.3f %.7f %.7f %.7f %.7f'%(width,tv,.5*(1+tv),best(p,q),best(q,p)))
# For width .025, L1 histogram error <= width times integral absolute slope.
# q(e) has total variation twice its peak; mixtures cannot increase it.
# Conservative all-real bound adds tail probabilities outside the finite grid.
peak=np.sqrt(2/np.pi)/3.22
bound=tv+2*peak*width+p[0]+q[0]+p[-1]+q[-1]
print('TV upper diagnostic %.6f max any size-.05 power bound %.6f'%(bound,.05+bound))
