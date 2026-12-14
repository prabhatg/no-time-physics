"""After scoring. Test whether the residual at equal centers is tied to packet width."""
import numpy as np
from bounded import run,matrix,lib
from scipy.special import jv
import json
# Repeat link law with swapped, equal or different launch widths.
def test(s,r,M=180,t=148,mu=48):
    x=np.arange(-M,M+1)
    B=2*jv(np.arange(0,int(2*t)+100),2*t)
    B[0]/=2
    psi=np.zeros((5,len(x),len(x)))
    psi[0]=np.exp(-((x[None,:]+mu)*s)**2-((x[:,None]+mu)*r)**2)
    psi/=np.linalg.norm(psi)
    out=np.empty_like(psi)
    lib.evolve(len(x),len(B),B,matrix('pair'),psi,out)
    p=(out**2).sum((1,2))
    assert abs(p.sum()-1)<1e-10
    C=(p[3]-p[4])*np.sqrt(3)/4
    J=np.array([-np.sqrt(20/3),np.sqrt(28/3)])*C
    print('widths',s,r,'origin',mu,'T',t,'C',C,'both impulses',J,'pair',sum(p[3:]))
    return C
a=test(.18,.24)
b=test(.24,.18)
c=test(.21,.21)
assert max(abs(a+b),abs(c))<1e-10
for mu in (24,72,96): test(.18,.24,210,170,mu)
D={tuple(c):np.array(a) for c,a in json.load(open('lattice.json'))}
def readout(p):
    a,b=p[3:5]
    return np.array([a+b,np.sqrt(3)/4*(a+b),np.sqrt(3)/4*(a-b)])
errors=[]
for mode,d,w,M,t in D:
    if mode=='pair' and (M,t)==(180,148):
        y=readout(D[mode,d,w,M,t])
        z=readout(D[mode,d,w,M,120])
        g=readout(D[mode,d,w,152,120])
        print('convergence',d,w,'box',max(abs(g-z)),'late',max(abs(y-z)))
        errors.append(max(abs(y-z)))
print('late max',max(errors))
print('identity, single',D['free',0,1,152,120][:5],D['single',0,1,152,120][:5])
# Repeat the unconstrained release/angle witness from Z3.
for q,s2 in [(.8,.25),(.4,.5)]:
    print('q and sin squared',q,s2,'calibration',.9*q*s2,'pair',.9*q,'symmetric input C',.9*q*np.sqrt(s2*(1-s2)))
