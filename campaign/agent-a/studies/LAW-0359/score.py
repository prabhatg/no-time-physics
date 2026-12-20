"""Score the blinded function, exhibit indistinguishable unitary completions, check the bin."""
import numpy as np
from source import case,grid,C
from math import log
from scipy.stats import binom
from predict import intervals
def fmt(*x):return ' '.join('%.10g'%y for y in x)
for s,t in zip(open('held.dat'),open('prediction.dat'),strict=True):
    n,*v=s.split();m,*w=t.split();assert m==n
    x,y,z,*energy=map(float,v);b,l,h,ll,hh=map(float,w)
    p=x+y
    print(n,'direct residual incident mean energy',fmt(y/p,abs(b-y/p),p,sum(energy)))
    assert abs(b-y/p)<1e-9 and l<=y/p<=h and h-l<.1 and ll<=y/p<=hh
    assert (n=='control') == (l<=.76404<=h)
    if n!='ref':continue
    print('KL twice 100 at .76404 vs fitted center',fmt(200*(.76404*log(.76404/b)+.23596*log(.23596/(1-b)))))
    print('combined .01 calibration failure plus tag alpha .04')
    null=.02+.98*(1.1*h/(1+.1*h))
    alt=.98*.9*.76404/(1-.1*.76404)
    cut=1+int(binom.ppf(.96,100,null))
    print(cut,fmt(binom.sf(cut-1,100,null),binom.sf(cut-1,100,alt)))
    # Any discrete mixture below can be implemented by allocating s subintervals.
    I=np.eye(3)
    for perm in [[1,2,0],[2,0,1]]:
        Q=(1-x-y)*I+(x-z)*I[[1,0,2]]+(y-z)*I[[2,1,0]]+2*z*I[perm]
        assert min(x-z,y-z,1-p,z)>0 and np.allclose(1-Q.diagonal(),[p,x+z,y+z])
        print('cycle extreme at fixed returns',fmt(Q[2,0]/p))
    # Mismatched spectral weights for one return column
    s0,f=grid(512)
    A=case(1)[-1](s0)
    Q=abs(A)**2
    for beta in [-1,0,1]:
        wt=f*(1+beta*((s0-4.0004)/.08)**2*2)
        if beta<0: wt=f*(1-((s0-4.0004)/.08)**2)
        wt/=wt.sum()
        changed=1-wt@Q[:,2,2]
        print('M weight',beta,'TV and inferred B',fmt(abs(wt-f).sum()/2,.5+(changed-x-z)/(2*p)))
    # Energy-dependent re-routing retaining total absorptive rate and all neutral probes.
    for target in [0,.45,.76404,1]:
        T=np.sqrt(Q[:,1,0]+Q[:,2,0])
        print('unresolved cut split',fmt(target,f@(target*T*T)/p))
    P=1-Q[:,0,0]
    y1=Q[:,2,0]
    def integrals(F):return f@F
    # A control eta varies the pump and all counted widths by a common scale exp(eta).
    # b kept fixed for a physical susceptibility. Full inverse includes Re Sigma.
    g,bare,_,_,D,_=case(1)
    from source import J
    se=J(s0)@g
    def val(e):
        d=D(s0)-(np.exp(e)-1)*se
        fac=np.exp(2*e)*abs(D(s0)/d)**2
        return (f@(fac*y1))/(f@(fac*P))
    derivative=2*(1+(se/D(s0)).real)
    direct=(f@(derivative*(y1-(y/p)*P)))/p
    print('externally modulated widths dB analytic finite difference',fmt(direct,(val(1e-5)-val(-1e-5))/2e-5))
    assert abs(direct-(val(1e-5)-val(-1e-5))/2e-5)<1e-9
    # channel weights predict electric and gravitational averages
    ml,mh=.0656413936337,1.25114250128
    E=np.sqrt(s0);Em=Es=0
    for mass,j in [(ml,1),(mh,2)]:
        L=(s0+ml*ml-mass*mass)/(2*E);k=np.sqrt(L**2-ml*ml)
        R=k*(1/L+1/(E-L))
        Em+=f@(Q[:,j,0]*R)/p;Es+=f@(Q[:,j,0]*k*R)/p
    print('hard-track A H+',fmt(Em,Es))
# Null response and lossless fourth channel
for perm in [[1,0,3,2],[2,3,0,1]]:
    S=np.eye(4)[perm]
    assert np.all(S==S.T) and not np.any(S.diagonal())
    print('matched four returns, pump mixed',S[2,0])
assert np.all(1-abs(np.eye(3).diagonal())**2==0)
print('identity has no conversions, B undefined')
