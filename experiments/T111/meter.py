"""Two independent evaluations: stopping-time convolution and joint tilted CTMC."""
from functools import lru_cache
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import eig
from scipy.sparse import bmat,coo_matrix,csr_matrix,diags,eye,kron
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammainc,gammaln
from counter import generator,CFG as counter_fixture
from irregular import SOURCE,H,B

cfg=json.loads((Path(__file__).parent/'inputs/transfer.json').read_text())
old=json.loads((Path(__file__).parent/'inputs/T92_cases.json').read_text())['cases']
p=next(r['p'] for r in old if r['case']==cfg['capture_case'])
b31=json.loads((Path(__file__).parent/'T102_calibration.json').read_text())
upstream=next(row for row in b31['cases'] if row['case']=='held')
assert p==upstream['p'] and cfg['A']==b31['gap_A'] and cfg['B']==b31['gap_B']
assert cfg['lambda_travel']==b31['travel_rate'] and cfg['deadline']==b31['counter']['deadline']
for key in ('M','B','attempt_rate'):
    assert counter_fixture[key]==b31['counter'][key]
assert counter_fixture['delta']==b31['counter']['gap'] and cfg['threshold']==b31['counter']['N']
threshold=b31['counter']['N']
deadline=cfg['deadline']
bins=cfg['trigger_bins']
gaps={'A':cfg['A'],'B':cfg['B'],'exchange':cfg['B']-cfg['A']}
Q=generator(threshold)
trans=Q[:-1,:-1]
trigger=Q[-1,-2]
ev,V=eig(trans)
v0=np.zeros(threshold)
v0[0]=1.
weights=V.sum(axis=0)*np.linalg.solve(V,v0)
mean_trigger=float(-np.linalg.solve(trans,v0).sum())

def cdf(t):
    return float((1-weights@np.exp(ev*t)).real)

def carrier_matrix(g):
    index={u:i for i,u in enumerate(g.nodes)}
    rr=[]; cc=[]; vv=[]
    for u in g.nodes:
        children=g.out[u]
        if children:
            i=index[u]
            rr.append(i); cc.append(i); vv.append(-1.)
            for v in children:
                rr.append(index[v]);cc.append(i);vv.append(1/len(children))
    return index,coo_matrix((vv,(rr,cc)),shape=(len(index),)*2).tocsr()

def reference(g,omega,half_bins=False):
    """Accumulate flux continuously at the actual 3→4 jump on tensor states."""
    ids,L=carrier_matrix(g)
    n=len(ids)
    moving=np.array([float(bool(g.out[u])) for u in g.nodes])
    local=L+diags(1j*omega*moving)
    gen=kron(csr_matrix(trans),eye(n))+kron(eye(threshold),local)
    f=np.zeros((2,n*threshold),complex)
    for j,u in enumerate((H,B)):
        if u in ids:
            f[j,(threshold-1)*n+ids[u]]=trigger
    A=bmat([[gen,None],[csr_matrix(f),csr_matrix((2,2))]],format='csr')
    y=np.zeros(n*threshold+2,complex)
    y[ids[SOURCE]]=1
    if half_bins:
        states=expm_multiply(A,y,start=0,stop=deadline,num=81,endpoint=True)
        return np.diff(states[:,-2:],axis=0)
    results=[]
    for a,b in zip(bins,bins[1:]):
        previous=y[-2:].copy()
        y=expm_multiply((b-a)*A,y)
        results.append(y[-2:]-previous)
    return np.asarray(results)

@lru_cache(None)
def kernel(k,omega,a,b):
    # Include only triggers in [a,b], after a complete traversal of k links.
    if k<=0:
        raise ValueError('A positive number of transit links is required')
    logfac=gammaln(k)
    def f(s):
        density=np.exp((k-1)*np.log(s)-s-logfac)
        w=density*(cdf(b)-cdf(max(a,s)))
        return np.array([w*np.exp(1j*omega*s),w*s])
    total=np.zeros(2,complex)
    for lo,hi in ((0,a),(a,b)):
        if hi>lo:
            total+=quad_vec(f,lo,hi,epsabs=1e-13,epsrel=1e-12)[0]
    return total

def convolution(paths,port,omega):
    dist=paths.get(port,{})
    values=[];moments=[]
    for a,b in zip(bins,bins[1:]):
        accum=np.zeros(2,complex)
        for k,w in dist.items():
            accum+=w*kernel(k,omega,a,b)
        values.append(accum[0]);moments.append(accum[1].real)
    return np.array(values),np.array(moments)

def mean_rival(paths,port):
    return sum(w*gammainc(k,mean_trigger) for k,w in paths.get(port,{}).items())*p
