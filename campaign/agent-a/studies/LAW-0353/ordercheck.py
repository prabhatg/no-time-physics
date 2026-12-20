"""Exploratory order-only spectral maps. Run python ordercheck.py > ordercheck.log."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.spatial.distance import cdist
from scipy.optimize import brentq
from flint import arb as R, ctx
ctx.prec=160
def certified(x):
    # Durable bound for all printed arithmetic midpoints, rounded to nearest.
    a=f'{float(x.mid()):.10f}'
    assert abs(x-R(a)) < R('5.1e-11')
    return a
def draw(n,j):
    rng=np.random.default_rng(35390000+100*n+j)
    t0=rng.random(n)**.25
    t=(1-t0)*rng.choice([-1,1],size=n)
    x=rng.standard_normal((n,3))
    x*= (t0*rng.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    C=t[:,None]-t>cdist(x,x)
    L=(C & (C.astype(float)@C==0)).astype(float)
    D=L-L.T
    u=np.linalg.eigvalsh(1j*D)
    # All matrix entries are integers. The squared sum is at most n^4 <= 2^40.
    P=int(np.sum(D*D))
    Q=int(np.sum((D@D)**2))
    assert max(abs(u+u[::-1]))<1e-9
    assert abs(u@u-P)<1e-10*P and abs(np.sum(u**4)-Q)<1e-10*Q
    hist=np.histogram(abs(u)/np.sqrt(P/n),[0,.125,.25,.5,1,2,4,np.inf])[0]
    assert sum(hist)==n
    # Marked events external to the random sample.
    clock=int(np.sum(t>np.linalg.norm(x,axis=1)))
    left,right=[-t>np.linalg.norm(x-[a,0,0],axis=1) for a in [-.2,.2]]
    pair=int(np.sum(left)+np.sum(right))
    shared=int(np.sum(left & right))
    return P,Q,hist,clock,pair,shared
def read(n,clock,pair,shared):
    tau=(clock/n)**.25 if clock else None
    # Ratio of common subvolume to average marginal volume.
    if 0<2*shared<pair:
        f=2*shared/pair
        d=brentq(lambda r:(1-r)**2*(1+2*r)/(1+r)**2-f,0,1)
    else:d=None
    return tau,d
def diagnostic(records,target):
    e=np.array([x/target-1 for x in records if x is not None])
    return len(records)-len(e),sum(abs(e)<=.15),f'{np.sqrt(np.mean(e**2)):.6f}' if len(e) else 'NA'
def main():
    print('n trial tr2 tr4 folded_hist_7bins clock sumPair shared A1step1 A1step4')
    for n in (128,256,512,1024):
        rows=[];ticks=[];lengths=[]
        for j in range(12):
            P,Q,hist,clock,pair,shared=draw(n,j)
            k=R(n*Q)/R(P*P)
            assert k>1
            values=[(1+t)/(1+2*t+t*t*k).sqrt() for t in [1,4]]
            assert values[0]>values[1]>0
            print(n,j,P,Q,*hist,clock,pair,shared,*map(certified,values))
            rows.append(values)
            a,b=read(n,clock,pair,shared)
            ticks.append(a);lengths.append(b)
        print('readout n missing pass15 relativeRMSvalid',n)
        print('time',*diagnostic(ticks,.5))
        print('length',*diagnostic(lengths,.2))
        print('map n t law A0 meanA1 minA1 maxA1 ratioAtMean_SM0_SMconformal_MSSM0_MSSMconformal')
        for t,seq in zip([1,4],zip(*rows)):
            for law,scale in [('step',R(1)),('exp',1/R(2).sqrt())]:
                mid=sum(seq)*scale/len(seq)
                ratios=[(mid*c/(12*R.pi())).sqrt() for c in [4,0,111,13]]
                print('map',n,t,law,'0.5',*map(certified,[mid,min(seq)*scale,max(seq)*scale,*ratios]))
if __name__=='__main__':main()
