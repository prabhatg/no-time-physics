"""Conditional summaries only. No global CKM refit or combined EDM fit."""
from model import *
from scipy.special import ndtr,ndtri
from scipy.integrate import quad
from math import exp,log,atan,hypot,sqrt,pi
from scipy.stats import ncx2,chi2
import z3 as z
def integral(f):return quad(f,0,1,epsabs=1e-14,epsrel=1e-11)[0]
def finite_bound(n,q):
    tb=1.002-.024*n
    e=q**2*sqrt(1-tb*tb)/tb
    R=((.00389+.00016*n+e)/(.0407-.0013*n-e))**2
    print('one-sided n, s/b cap, remainder, Rmax, D1cap, size ceiling',fmt(n,q,e,R,R*(.009+n*.010),4*ndtr(-n)))
finite_bound(2.4,.022)
finite_bound(2.5,.025)
finite_bound(3,.025)
# One-sided 2.4 errors, q<=.022. Use rational upper remainder rounding.
q=z.RealVal
E,R,S,D=z.Reals('E R S D')
s=z.Solver()
tb=q('.9444')
s.add(E>=0,E*E*tb*tb<=q('.022')**4*(1-tb*tb),E>q('.000169'))
print('remainder endpoint',s.check())
assert s.check()==z.unsat
s=z.Solver()
s.add(R>=0,R*q('.037411')**2<=q('.004443')**2,S>=0,S<=q('.033'),D==R*S,D>=q('.000466'))
print('D1 endpoint',s.check())
assert s.check()==z.unsat
for year,res,err in [(2026,[.0016,.009],[.0007,.010]),(2025,[.0016,-.001],[.0007,.012])]:
    obs,sd=np.array(res),np.array(err)
    print('PDG',year,'SM relative to saturated, p',fmt(exp(-.5*norm(obs/sd)**2),chi2.sf(norm(obs/sd)**2,2)))
    bfs=[]
    for k in [2,0,1]:
        r=build(low,k)
        v=leading(r,2000)[0][:2]/sd
        def like(l):
            x=v*10**(-2*l)
            return exp(x@(obs/sd)-.5*x@x)
        b=integral(like)
        bfs.append(b)
        print('k, LR2, BF, Fisher(log L) at 2, size .05 power',k+1,fmt(like(0),b,4*v@v,ncx2.sf(chi2.ppf(.95,2),2,v@v)))
    print('mixture BF',fmt(np.mean(bfs)))
for k in [2,0,1]:
    r=build(low,k)
    x,V=r['x']*174/2000,r['V']
    a=V.conj().T@x
    # down left coupling gL -> gL + loss/2. Include d,s in hadronic width.
    gL,gR=-.5+.231/3,.231/3
    shift=gL*abs(a)**2/(gL*gL+gR*gR)
    rb=.21588
    dr=rb*(shift[2]-np.array([.22,.22,rb])@shift)
    sig=hypot(.00066,.00003)
    print('k, shift Rb, pull, LR vs SM, power',k+1,fmt(dr,(.21629-rb-dr)/sig,exp(dr*(.21629-rb-dr/2)/sig**2),ncx2.sf(chi2.ppf(.95,1),1,(dr/sig)**2)))
    # Bound Eqs 32-33 of 2103.04798; include charged-current normalization drift as a separate first-order stress.
    for j in (0,1):
        lam=abs(V[2,j]*V[2,2])
        F=abs(a[j]*a[2])/lam
        dlam=norm(x)**2*(1/abs(V[2,j])+1/abs(V[2,2]))/2
        print('d or s',j,'abs Xqb, ratio to lambda, direct mixing cap, CC stress',fmt(F*lam,F,5*F+400*F**2,2*dlam))
