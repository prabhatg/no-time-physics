"""Two-mode analogue. T in seconds, g n / hbar in rad/s."""
from history import *
from scipy.stats import norm
K=sqrt(.3)*100
for Y in [1,3]:
    A=K
    lo,hi=(amp(r,Y) for r in (1.6,2.))
    L=np.log(lo/hi)
    out('Y T K final attraction gains log contrast',Y,Y/100,A,4*A,lo,hi,L)
    # direct evolution of density and phase, complex amplitude of a traveling seed
    for r,target in [(1.6,lo),(2.,hi)]:
        T=Y/100
        ek=K*r*r
        d=solve_ivp(lambda t,y:[2*ek*y[1],-(ek/2-4*K*t/T)*y[0]],(0,T),[1+0j,-.5j],
            method='DOP853',rtol=1.e-11,atol=1.e-13)
        assert d.success and abs(abs(d.y[0,-1])-target)<1e-8
    if Y==1:assert L<0
    else:assert L>0
for contrast,n,sigma,bias in [(L,24,.2,.03),(-np.log(amp(1.6,1)/amp(2.,1)),441,.2,.03)]:
    se=sigma/sqrt(n)
    gate=bias+norm.ppf(.995)*se
    power=norm.sf((gate+bias-contrast)/se)
    out('n contrast se threshold worst_power',n,contrast,se,gate,power)
    assert power>.99
