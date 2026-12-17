"""Real antisymmetric generator after removing the phase (-i)^j at j radial quanta."""
from math import comb,sqrt,pi
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
import numpy as np

def key(n):
    return [(a,b,c) for a in range(n+1) for b in range(n+1-a) for c in range(n+1-a-b)]
def weights(n):
    return {(a,b,n-a-b):comb(n,a)*comb(n-a,b) for a in range(n+1) for b in range(n-a+1)}
def run(n):
    pp=key(n)
    ids={p:i for i,p in enumerate(pp)}
    j=n-np.array(pp).sum(axis=1)
    rows=[];cols=[];vals=[]
    for h,p in enumerate(pp):
        for i,m in enumerate(p):
            if not m:continue
            q=list(p);q[i]-=1
            rows.append(ids[tuple(q)])
            cols.append(h)
            vals.append(m*sqrt((1+j[h])/n))
    op=coo_matrix((vals,(rows,cols)),shape=(len(j),)*2).tocsr()
    op=op-op.T
    w=weights(n)
    Z=sum(m*m for m in w.values())
    A=9*sum(m*m for m in weights(n-1).values())/Z
    y=np.array([w.get(p,0)/sqrt(Z) for p in pp])
    d=y*np.exp((2j*pi/3)*np.array([(b+2*c)%3 for _,b,c in pp]))
    assert np.linalg.norm(op@d)<1.e-12
    assert np.max(abs(d*d.conj()-y*y))<1e-13
    assert abs(np.linalg.norm(op@y)**2/n-A)<1e-11
    times=np.linspace(0,3,121)
    raw=expm_multiply(op,y,start=0,stop=3,num=121,traceA=0)
    p=raw*raw
    assert np.max(abs(p.sum(axis=1)-1))<1e-11
    z=p@(j/n)
    h=np.argmax(z)
    s=pi/sqrt(8+10/n)
    peak=expm_multiply(op*s,y,traceA=0)**2
    z1=peak@(j/n)
    lower=A/(2+2.5/n)
    assert z1>lower and z[h]>.25
    print('n dim A T_grid z_grid T_proof z_bound z_exact Pr_any sd_fraction',n,len(y),
          *['%.9g'%x for x in (A,times[h],z[h],s,lower,z1,peak[j>0].sum(),sqrt(max(0,peak@((j/n-z1)**2))))])
if __name__=="__main__":
    for n in [1,4,12,24,48]:run(n)
