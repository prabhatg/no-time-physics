"""Independent finite differences for smeared operators and a repeatability check."""
import sys
from pathlib import Path
from shared import get,covers
from common import intervals
from scipy.linalg import eigvalsh,eigh
import numpy as np
def table(path):
    t=np.loadtxt(path,skiprows=1)
    assert t.shape==(96,7) and np.isfinite(t).all()
    return {tuple(row[:4]):row[4:] for row in t}
a,b=table('scan.txt'),table(sys.argv[1])
assert len(a)==96 and a.keys()==b.keys()
def good(pair):
    x,y=pair
    return x*y<0 and .95<=-x/y<=1.05
for k,(scale,u,v) in a.items():
    if k[1]==1 and k[0]>=512:continue
    assert np.allclose([u,v],b[k][1:],atol=2e-6,rtol=2e-4)
    assert good((u,v))==good(b[k][1:])
for j in (0,1):
    for d in (.1,.03,.01):
        rows=[v[1:] for (n,e,t,h),v in b.items() if t==d and h==j and e!=1]
        assert len(rows)==12
        print('shift',j,'delta',d,'opposite',sum(x*y<0 for x,y in rows),'pass',sum(good(pair) for pair in rows))
x,r=get(4,128,0)
x=np.round(x,7)
C=covers(r)
I=np.eye(len(r))
W=np.linalg.inv(I-C)
c=intervals(r)
chi=np.sin(x[:,0]*7+x[:,1])
for e in (.3,.1,.03):
    w=1-e
    B=r*e*w**c*(1-9*c*e/w+8*c*(c-1)*(e/w)**2-4/3*c*(c-1)*(c-2)*(e/w)**3)
    def score(A):
        z=np.linalg.inv(I-C*np.exp(1j*A))/np.maximum(W,1)
        g=np.linalg.inv(z*B-I)
        d,V=eigh(1j*(g-g.conj().T))
        D=V/np.hypot(d,.03)**.5
        return -np.arctan(eigvalsh(D.conj().T@(g+g.conj().T)@D)).sum()
    base=score(0)
    out=[]
    for i in range(2):
        u,v=x.T[[i,i+1]]
        A=(np.outer(u,v)-np.outer(v,u))/2
        h=.01
        hi,lo=score(h*A),score(-h*A)
        assert abs(hi-score(h*A+chi-chi[:,None]))<1e-9
        fine=score(h*A/2)
        out.append((4*(fine-base)*8/h**2-(lo+hi-2*base)/h**2)/3)
    assert np.allclose(out,b[128,e,.03,0][1:],rtol=5e-4,atol=1e-7)
    print('128 centers and Richardson checked',e)
