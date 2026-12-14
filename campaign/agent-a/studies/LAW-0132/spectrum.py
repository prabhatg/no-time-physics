"""Uniform graph statements, stationary spectral checks and finite predictors."""
from returns import *
from itertools import combinations
from math import pi,cos
import numpy as np
dual=[164,168,84,160,132,24,84,48,36,8,84,0,4,120,84,144]
edges=[(s,s+5-8*h,h) for s,h in product(range(16),[0,1]) if 0<=s+5-8*h<=15]
with open('certificate.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['s','t','H','value','dual_drop','slack'])
    for s,t,h in edges:
        lhs=(2*s-15)**2-85;rhs=dual[s]-dual[t]
        assert lhs<=rhs and (t-s)%8==5
        wr.writerow([s,t,h,lhs,rhs,rhs-lhs])
    # any eight integer representatives in 0...15 give the variance lower bound
    for bit in product([0,8],repeat=8):
        S=[i+x for i,x in enumerate(bit)]
        assert 8*sum(s*s for s in S)-sum(S)**2>=336
def exact(h):
    s=[0]
    for x in h:s.append(s[-1]+5-8*x)
    assert s[-1]==0
    origin=min(s)
    return [t-origin for t in s[:-1]]
def check(h):
    s=exact(h);n=len(h)
    assert max(s)<=15
    var=F(n*sum(i*i for i in s)-sum(s)**2,n*n)
    sp=np.fft.fft(np.array(h)-5/8)/n
    den=abs(1-np.exp(2j*pi*np.arange(1,n)/n))**2
    val=(abs(sp[1:])**2/den).sum()
    assert abs(val-float(var)/64)<1e-9 and F(21,4)<=var<=F(85,4)
    return max(s),var,val
# Enumerate all simple directed cycles once, from minimum stock.
def cycles(start,path):
    for u,v,h in edges:
        if u!=path[-1]:continue
        if v==start:yield path
        elif v>start and v not in path:yield from cycles(start,path+[v])
cycs=[c for i in range(16) for c in cycles(i,[i])]
with open('cycles.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['cycle','length','mean','capacity','stock_variance','weighted_spectrum'])
    for c in cycs:
        h=[(x+5-y)//8 for x,y in zip(c,c[1:]+c[:1])]
        assert sum(h)*8==5*len(h)
        wr.writerow([' '.join(map(str,c)),len(c),F(sum(h),len(h)),*check(h)])
print('edges',len(edges),'cycles',len(cycs))
for c in [[0,5,2,7,4,1,6,3],[0,5,10,15,12,9,6,3]]:
    print('extreme',c,check([(i+5-j)//8 for i,j in zip(c,c[1:]+c[:1])]))
# Check normalized spectral mass and phase from visible records on two cyclic families
with open('phase.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['L','T','N','capacity','variance','mass','rms_count','real_correlation','correlation_formula','observable_lag1','lag8'])
    for L in [1,8,16,64,256,2048]:
        h,s=ring(L);T=len(h)
        cap,var,val=check(h)
        # minimal stock compatible with a full period of past observations
        m=np.asarray(exact(h));lam=np.exp(2j*pi*5/8)
        assert np.max(abs(np.roll(m,-1)-m-5+8*np.asarray(h)))==0
        f=np.exp(2j*pi*m/8)
        assert max(abs(np.roll(f,-1)-lam*f))<1e-9
        x=np.asarray(h)-5/8
        for n in [8,16,24,32,64,128]:
            # translate the forward observable by N so only previous labels appear
            G=sum(np.roll(x,j)*j for j in range(1,n+1))/n
            # above is past weighted with oldest label most heavily
            z=np.exp(2j*pi*G)
            S=sum(np.roll(x,j) for j in range(n))
            v=(S*S).mean()
            assert max(abs(S))<=1
            corr=np.mean(np.roll(z,-1)*np.conj(lam*z))
            pred=1-(1-cos(2*pi/n))*v
            assert abs(corr-pred)<1e-9
            wr.writerow([L,T,n,cap,var,val,v**.5,corr.real,pred,np.mean(x*np.roll(x,1)),np.mean(x*np.roll(x,8))])
# Hidden-state filtering for every attainable interval, any horizon up to 128.
intervals={(0,15)}
for n in range(128):
    step=set()
    for l,u in intervals:
        for h in [0,1]:
            a,b=max(0,l+5-8*h),min(15,u+5-8*h)
            if a<=b:step.add((a,b))
    intervals|=step
with open('filter.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['lo','hi','horizon','min_count','max_count'])
    for l,u in sorted(intervals):
        states={(s,0) for s in range(l,u+1)}
        for m in range(1,129):
            states={(s+5-8*h,c+h) for s,c in states for h in [0,1] if 0<=s+5-8*h<=15}
            lo=max(0,(l+5*m-15+7)//8);hi=min(m,(u+5*m)//8)
            assert {k for _,k in states}==set(range(lo,hi+1))
            if m in [1,7,64,128]:wr.writerow([l,u,m,lo,hi])
print('reachable intervals',len(intervals),'horizons through 128')
