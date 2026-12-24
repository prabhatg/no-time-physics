"""Dimensionless counting, susceptibility, and edge conditions. Masses in MeV."""
from math import exp,log,sqrt
from fractions import Fraction as F
import numpy as np
mp,mn,md=938.27208943,939.56542194,1875.612945
c=28/79
d=1-c
u=mn/mp
g=sqrt(1.5)
def out(*xs):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in xs))
def reversal(R,cap=u,C=c):return (R*C-cap)/(R-cap)
def ratio(r,cap=u,C=c):return cap*(1-r)/(C-r)
def equilibrium(extra=0):
    # One extra chiral Weyl charge per event optionally stored in the spectator
    return 17*d/(165+72*extra)
def loss(t,extra=0):
    return (1-equilibrium(extra))*(-np.expm1(-t))
def depth(r,extra=0):return -log(1-r/(1-equilibrium(extra)))
def hratio(t,extra=0):
    return ratio(loss(t,extra))
def exact():
    # B,L,Y rows of one SM generation times three, plus one Higgs doublet
    z=F(0)
    charges=[(18,F(1,3),0,F(1,6)),(9,F(1,3),0,F(2,3)),
      (9,F(1,3),0,-F(1,3)),(6,0,1,-F(1,2)),(3,0,1,-1),(4,0,0,F(1,2))]
    M=sum(n*np.outer(np.array(v,dtype=object),v) for n,*v in charges)
    assert np.array_equal(M,[[4,0,2],[0,9,-6],[2,-6,11]])
    I=np.array([[7,-F(4,3),-2],[-F(4,3),F(40,9),F(8,3)],[-2,F(8,3),4]],dtype=object)*F(1,24)
    assert np.array_equal(M@I,np.eye(3,dtype=int))
    P=np.array([[0,1],[-1,1],[0,0]],dtype=object)
    K=P.T@I@P
    K[0,0]+=2
    assert K[0,0]==F(59,27) and K[1,0]==-F(7,54) and K[1,1]==F(79,216)
    out('K and sphaleron coefficient',*K.ravel(),-K[1,0]/K[1,1])
    assert list(np.array([1,1])@K)==[F(148,72),F(17,72)]
if __name__=='__main__':
    exact()
    out('u g',u,g)
    for C in (1,c,12/37):
        out('Kmin bulk finite; required edge and minimum pair release for target low',
            C,u/C,g*u/C,5.26*mp*C,5.26*mp*C/g-mn)
        for R in (5.26,5.36,5.46):
            if C<1:out('R minimum negative fraction bulk finite',R,reversal(R,u,C),reversal(R,u*g,C))
    out('500 early 103 late',ratio(103/500,1),ratio(103/500))
    for h in [1,1.088835104,1.119081858,g]:
        out('E over mu Q, one-sign ceiling at 28/79 and 12/37',h,h*u/c,h*u*37/12)
    out('isolated thresholds allow m0 between',mn/2,g*mn/2)
    for r in [0,.1,103/500,.25]:
        out('late negative fraction, ratio, d log R / dr',r,ratio(r),1/(c-r)-1/(1-r))
    for extra in (0,1):
        out('sterile cost, equilibrium A',extra,equilibrium(extra))
        for R in (5.26,5.36,5.46):
            r=reversal(R)
            t=depth(r,extra)
            dr=1-equilibrium(extra)-r
            slope=(1/(c-r)-1/(1-r))*dr*t
            assert abs(hratio(t,extra)-R)<1e-12
            assert abs((log(hratio(t*1.000001,extra))-log(hratio(t*.999999,extra)))/2e-6-slope)<1.e-7
            out('challenge, optical depth, dlogR/dlogdepth, dlogR/dlogLambda',R,t,slope,-8*slope)
            if R==5.36:
                for q in [1.1,1.5,2,3]:
                    a=(148+72*extra+17*c)/(165+72*extra)
                    log10_survive=-a*t*(q**7-1)/log(10)
                    out('Ti/Ts, log10 pre-crossover survival',q,log10_survive)
                # T^7 optical depth per e-fold. Transfer of late abundance to a modulated portal
                out('late equilibrium R signed',ratio(1-equilibrium(extra)))
    assert 5.26<ratio(103/500)<5.46
