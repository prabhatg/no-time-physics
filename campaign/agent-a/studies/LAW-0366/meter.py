"""Independent marked passage and hidden-edge test, after meterplan.md."""
from fractions import Fraction as F
from decimal import Decimal
import numpy as np
from scipy.stats import binom, binomtest

rng=np.random.default_rng(366418)
blocks=2048
cap=4096
q=1/6

def hidden(res):
    # Plane i lies between links i-1 and i. Resistance is reciprocal normal edge probability.
    p=res[0]/sum(res)
    duration=p*sum(i*x for i,x in enumerate(res))
    assert max(F(1,x)+F(1,y) for x,y in zip(res,res[1:]))<=F(1,2)
    return p,duration

def law(L):
    # Transient sites 1 through L-1. Group the exact jump recurrence by step and exit.
    a=np.zeros(L-1)
    a[0]=1.
    rows=[]
    for h in range(1,cap+1):
        for hit,mass in enumerate((a[0]/2,a[-1]/2)):
            if mass>0:rows.append((mass,h,hit))
        a=(np.r_[a[1:],0]+np.r_[0,a[:-1]])/2
    # Count surviving binary skeletons exactly, including the subnormal L=4 tail.
    counts=[1]+[0]*(L-2)
    for _ in range(cap):
        counts=[x+y for x,y in zip([0]+counts[:-1],counts[1:]+[0])]
    survival=Decimal(sum(counts))/Decimal(2**cap)
    assert survival*524288<Decimal("5e-30")
    tail=float(survival)
    print("L",L,"one tape cap survival",format(survival,".8E"),"union bound",format(524288*survival,".8E"))
    rows.append((tail,0,0))
    prob,hits,flags=map(np.array,zip(*sorted(rows)))
    assert abs(prob.sum()-1)<1e-12 and abs(prob@flags-1/L)<1e-12
    assert abs(prob@hits-(L-1))<1e-11
    return prob,hits,flags

def power(L,N):
    # .99 L <= N/k <= 1.01 L
    lo=(100*N+101*L-1)//(101*L)
    hi=(100*N)//(99*L)
    return binom.cdf(hi,N,1/L)-binom.cdf(lo-1,N,1/L)

def report(label,good):
    k=int(good.sum())
    ci=binomtest(k,blocks).proportion_ci(.99)
    print(label,k,blocks-k,'%.8f %.8f'%(ci.low,ci.high))

for L in [4,16]:
    ref=hidden([F(12)]*L)
    alt=hidden([F(12)]*4+[F(6)]*(2*(L-4)))
    assert ref==(F(1,L),F(6*(L-1))) and ref[0]==alt[0]
    print('length exit meanT base',L,*ref,'subdivision',4+2*(L-4),*alt)
    prob,hits,flags=law(L)
    for N in (1024,524288):
        # The most likely class is last, computed by subtraction in multinomial sampling.
        A=rng.multinomial(N,prob,size=blocks)
        H=A@hits
        k=A@flags
        misses=A@(hits==0)
        del A
        assert H.min()>0
        T=H+rng.negative_binomial(H,q)
        t_ok=(misses==0)&(100*abs(6*H-T)<=T)
        r_ok=(misses==0)&(k>0)&(100*abs(N-L*k)<=L*k)
        print('N cap_failures no_exitL exact_range_power',N,misses.sum(),(k==0).sum(),'%.10f'%power(L,N))
        print('duration_RMS_relative %.8f'%np.mean((6*H/T-1)**2)**.5)
        report('duration',t_ok)
        report('range',r_ok)
        report('joint',t_ok&r_ok)
