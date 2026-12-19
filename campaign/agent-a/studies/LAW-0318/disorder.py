import numpy as np
import slab
from scipy.sparse import diags
from slab import ground,ham,sample,summarize
import sys
from pathlib import Path
def score(a,center,cut=3):
    V=a.sum()
    def block(q):
        h,L,M=ham(8,a,0,q,cut)
        if center:
            off=-(-1.)**np.arange(8)/4
            h=h+diags(((L+q)*off+off**2/2)@a)
        else:h=h-diags(a.mean()*M/8)
        e,p=ground(h);v=ground(h+diags(.02*M))[0]
        return np.array([e/V,v/V,(4-p**2@M)/V])
    s=block(0);t=block(.25)-s;u=block(.5)-s
    if center:assert abs(u[0])<1e-8 and abs(u[2]+2*s[2])<1e-8
    return np.array([s[2],t[0],t[1],t[1]-t[0],u[0],u[1],u[1]-u[0]])
assert np.allclose(score(np.ones(8),True),score(np.ones(8),False),atol=1e-10)
slab.rng=np.random.default_rng(318675)
vals=[];raw=[];counts=[]
for i in range(48):
    u,w,x,*_=sample(8,1)
    counts.append(u[0])
    if w is None:continue
    a=w[0];exact=np.diff(np.r_[x,x[0]+8])
    r=[score(a,False),score(a,True),score(exact,True),score(np.full(8,a.mean()),True),score(a,True,4)]
    vals.append(r);raw.append([i,*a,*exact,*np.ravel(r)])
print('N range and valid',min(counts),max(counts),len(vals))
print('Sigma, quarter offset, raw, subtracted, half offset, raw, subtracted')
for name,A in zip(('original','centered','exactLengths','equal','cut4'),np.transpose(vals,(1,0,2))):summarize(name,A)
v=np.array(vals)
summarize('paired raw improvement in absolute error', (abs(v[:,0,5]-.006397)-abs(v[:,1,5]-.006397))[:,None])
print('max cutoff deviation %.10f'%np.max(abs(v[:,1]-v[:,4])))
if '--write' in sys.argv:np.savetxt('disorder.dat',raw,fmt='%.11g')
assert np.allclose(np.loadtxt('disorder.dat'),raw,rtol=2e-8,atol=1e-9)
