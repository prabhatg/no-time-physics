"""Z3 algebra over reals plus exact outward input boxes. No QR samples needed."""
import z3 as z
from fractions import Fraction as Q
import numpy as np
from gate import interp
from scipy.special import ndtr,ndtri
def check(label,ass):
    s=z.SolverFor("QF_NRA")
    s.add(*ass)
    s.set(timeout=10000)
    r=s.check()
    print(label,r)
    assert r==z.unsat
a,b,p,q=z.Reals('a b p q')
check('project',[a>=0,b>=0,p>=0,q>=0,p+q<=1,p*(1-p)*z.If(a>=b,a-b,b-a)>(1-p)*a+(1-q)*b])
check('reactor low branch',[p>=0,p<=z.Q(1,2),4*p*(1-p)<=z.Q(971,10000),p>=z.Q(26,1000)])
check('largest column fraction IO',[p>=0,p<=1,q>=0,q<=z.Q(3356,10000),1-2*q*(1-p)<z.Q(3288,10000)])
# At either end of each linear interpolation both ±5 sigma inputs fit in the same rational box.
e,u=Q(".00000290"),Q(".000610")
for M in (1e7,1e9,1e12):
    y,s=interp(M)
    lo,hi=(y-5*s)[-3:],(y+5*s)[-3:]
    assert min(lo)>0 and hi[0]<=e and hi[1]<=u and lo[2]>.0098
    assert lo[1]>.000581 and hi[2]<.01034
# Use the wider lower endpoint for the box.
t=Q('.0098')
R=e*Q('.01034')/Q('.000581')**2
assert R<Q('.089')
G=Q(101,99)**2
assert G**3*R**2<Q('.209')**3
print("R upper %.8g block-ratio upper 0.209"%float(R))
for mode,floor,K in [('NO',Q('.948'),Q('9.6')),('IO',Q('.3288'),Q('1.97'))]:
    assert Q('.209')**3*K**2<floor**3
    print('exploratory necessary Mmax/Mmin >',float(K),mode)
lo=Q('.0731')*Q('.002166')/4
solar=Q('.00006998')
atm=Q('.002166')
for M in [137000000,14700000000,15700000000]:
    mid=2*Q('1.01')**2*Q('174.1')**2*10**9*e*u/M
    high=mid**2*(1+(u/t)**2)
    assert high<lo and mid**2<solar and mid**4<solar*atm
    print('M >=',M,'X <= %.8g middle <= %.8g'%(float(high),float(mid)))
    print('minimum lambda for two massive states %.6f'%float((solar*atm/mid**4)**.125))
    C=(M*mid)**4/(solar*atm)
    assert C<5550000**4
    print('necessary sqrt(M1 M2) GeV <= %.8g'%float(C**.25))
z90=ndtri(.95)+ndtri(.9)
print('one-sided d90 %.6g powers d=2.1,3 and required exposure factor from design d=2.1'%z90,
      *(round(float(ndtr(k-ndtri(.95))),6) for k in [2.1,3]),round(float((z90/2.1)**2),6))
