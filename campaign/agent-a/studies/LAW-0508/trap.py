"""Nico et al PRC 71 055502 (2005), Tables III, IV, VI, IX. Seconds, kV, ms, percent."""
import numpy as np
from scipy.stats import chi2, norm
# Series, detector voltage magnitude, nominal gold, number of lengths, storage, wavelength nm,
# tau, tauLost, stat, fBsc(percent), fLost(percent).
a=np.array([
 [121,27.5,20,8,10,.427,892.4,892.3,3.1,.664,.006],
 [125,27.5,20,2,10,.427,884.1,884.1,4.0,.664,.006],
 [130,30,20,2,10,.411,885.9,885.8,4.8,.578,.006],
 [134,30,20,2,10,.411,889.1,889.,5.,.578,.006],
 [140,32.5,20,8,10,.411,889.3,889.3,3.,.477,.004],
 [142,32.5,20,8,10,.455,891.8,891.8,2.4,.477,.004],
 [143,32.5,20,8,5,.440,892.3,892.2,2.3,.477,.004],
 [149,27.5,60,8,10,.440,909.9,902.7,2.6,2.374,.799],
 [151,32.5,60,7,10,.440,901.1,897.4,2.6,1.819,.414],
 [154,30,0,8,10,.440,888.,886.2,2.2,.194,.201],
 [155,32.5,0,8,10,.440,890.7,889.4,2.5,.183,.151],
 [166,27.5,40,3,10,.440,899.,897.7,4.4,1.49,.138],
 [170,27.5,0,8,10,.440,888.5,886.2,3.5,.242,.266]])
series,voltage,au,lengths,ms,wave,raw,y,sig,x,lost=a.T
full=np.ones(len(x),bool)
train=voltage<32.5
X=np.column_stack((np.ones(len(x)),x))
V=np.diag(sig**2)
def fit(A,V,mask):
    W=np.linalg.inv(V[np.ix_(mask,mask)])
    C=np.linalg.inv(A[mask].T@W@A[mask])
    mapping=C@A[mask].T@W
    b=mapping@y[mask]
    r=y[mask]-A[mask]@b
    return b,C,r@W@r,mapping
def show(name,A,V,mask=full):
    b,C,c,_=fit(A,V,mask)
    b0,C0,c0,_=fit(A[:,:1],V,mask)
    df=sum(mask)-A.shape[1]
    print(name,'tau %.8g se %.7g slope %.8g se %.8g chi2 %.8g df %d gof %.7g delta %.8g p %.7g'%(
        b[0],C[0,0]**.5,b[1],C[1,1]**.5,c,df,chi2.sf(c,df),c0-c,chi2.sf(c0-c,1)))
    return b,C
def hold(A,V,details=False):
    b,C,c,M=fit(A,V,train)
    P=A[~train]@M
    # held-out minus training-only prediction, with common noise propagated.
    D=np.eye(len(y))[~train]-P@np.eye(len(y))[train]
    r=D@y
    U=D@V@D.T
    q=r@np.linalg.solve(U,r)
    print('held-out',A.shape[1],'Q %.8g df %d p %.7g'%(q,len(r),chi2.sf(q,len(r))))
    if details:
        for rec,o,mu,e in zip(series[~train],y[~train],A[~train]@b,np.sqrt(np.diag(U))):
            print('series %d obs %.1f pred %.8g se_diff %.8g'%(rec,o,mu,e))
    return q
print('max table correction residual %.8g'%max(abs(raw/(1+lost/100)-y)))
b,C=show('primary',X,V)
print('relative slope %.7g'%(100*b[1]/b[0]))
assert abs(b[0]-886.3)<.5 and abs(100*b[1]/b[0]-.74)<.06
show('train',X,V,train)
q0=hold(X[:,:1],V)
q1=hold(X,V,True)
assert q1<q0
z=norm.isf(.025/2)+norm.ppf(.90)
print('slope power90 %.8g'%(z*C[1,1]**.5))
for f in [0,20,40,60]:show('drop%d'%f,X,V,au!=f)
# Linearized common sensitivities. Scale by largest physically possible first-order
# non-return slope of 9 s per percent, independent of test outcomes.
for mix in [0.,1.]:
    loss=9*lost
    back=9*x
    Vs=V.copy()
    for v in [np.eye(len(x))*.05,(au[:,None]==np.unique(au)[None,:])*.07]:
        H=v@v.T
        Vs+=H*(np.outer(loss,loss)+np.outer(back,back)+mix*(np.outer(loss,back)+np.outer(back,loss)))
    show('sensitivity%d'%mix,X,Vs)
    hold(X,Vs)
# Within-metal dependence identifiable after conditioning on layer group.
D=np.column_stack([np.ones(len(y))]+[au==u for u in [20,40,60]])
b1,C1,c1,_=fit(D,V,full)
b2,C2,c2,_=fit(np.column_stack((D,x)),V,full)
print('within layer slope %.8g se %.8g delta %.8g p %.8g'%(b2[-1],C2[-1,-1]**.5,c1-c2,chi2.sf(c1-c2,1)))
for name,q in [('extra loss per ms',ms),('wave',wave)]:
    M=np.column_stack((X,q))
    u,L,t,_=fit(M,V,full)
    print(name,'slope %.8g se %.8g'%(u[-1],L[-1,-1]**.5))
print('slope power90 within %.8g'%(z*C2[-1,-1]**.5))
tau=887.7
bottle=877.8
print('monitor update %.6g required loss %.8g sigma %.8g'%(886.3+1.4,1-bottle/tau,np.hypot(.3/tau,bottle*2.3/tau**2)))
time=np.array([5.,10.])
u=(1-bottle/tau)*time/10.
print('linear loss at 5 ms tau %.8g, 10 ms %.8g difference %.8g'%(*list(bottle/(1-u)),np.diff(bottle/(1-u))[0]))
# Version check: replace the PREPRINT Table VII terms by their journal counterparts ONLY
# as a diagnostic of why the tabulated corrected values match the preprint.
M=fit(X,V,full)[3]
update=np.select([wave==.427,wave==.455],[-.4,-.2],default=-.3)
print('TableVII diagnostic %.8g se_stat %.7g'%(M[0]@(y+update),C[0,0]**.5))
# Caylor et al arXiv 2506.01682v1, Table 4. Efficiencies are independently rounded in percent.
ep=np.array([99.3,99.3,99.4,99.4,99.5,99.5,99.5,96.7,97.8,99.6,99.7,98.3,99.4])
eh=np.array([99.8,99.8,99.7,99.7,99.9,99.9,99.9,85.3,95.3,93.6,95.5,96.3,91.0])
def effects(d):
    # Observed lifetime times efficiency ratio gives corrected lifetime.
    a=M[0]*y*d
    return np.array([a.sum(),a.clip(max=0).sum(),a.clip(min=0).sum()])
v=effects(.01*(eh/ep-1))
print('H2 1pct uniform %.9g range %.9g %.9g'%tuple(v))
from itertools import product
xbox=np.array(list(product([0,1],repeat=len(y))))
allshifts=xbox@(.01*M[0]*y*(eh/ep-1))
assert np.allclose([allshifts.min(),allshifts.max()],v[1:])
print('corners',len(allshifts),'required uniform %.8g required minimum peak %.8g'%(.01*9.9/-v[0],.01*9.9/-v[1]))
dl=.01*((eh-.05)/(ep+.05)-1)
dh=.01*((eh+.05)/(ep-.05)-1)
print('rounding worst down %.8g'%np.minimum.reduce([M[0]*y*dl,M[0]*y*dh,np.zeros(len(y))]).sum())
# Independent detector contrast forecast, conditions 149 vs 121 in a hypothetical crossover.
s=(1-eh/ep)
gap=.01*(s[7]-s[0])
print('H2 signed count contrast %.9g SE90 %.9g'%(gap,gap/z))
