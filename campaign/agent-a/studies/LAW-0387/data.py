"""Single marginalized CMB + BAO Gaussian approximation. No independent BBN product."""
import csv
from math import exp,sqrt,pi
from scipy.special import erfc
from scipy.integrate import quad
from mixture import R,A,norm
from locus385 import B,D,pad,C,Q
with open('planck.tsv') as f:
    row=next(csv.DictReader(f,delimiter='\t'))
m,s,b,cdm=[float(row[t]) for t in ('mean','sigma','standard','cdm_omega')]
def pull(r):return (b+4*r**4/7-m)/s
def lr(r):return exp((pull(0)**2-pull(r)**2)/2)
for r in (0,1,.5):
    z=pull(r)
    print('r',r,'Neff %.7f pull %.6f tail %.7f LR vs base %.8f'%(m+s*z,z,erfc(abs(z)/sqrt(2)),lr(r)))
assert pull(1)>1.96>pull(.5)
limit=(m+1.96*s-b)
print('delta limit %.6f r limit %.7f cool/hot %.6f Ztwo %.7f Zuniform %.7f'%(limit,(limit*7/4)**.25,lr(.5)/lr(1),(lr(.5)+lr(1))/2,quad(lr,0,1)[0]))
# Separate abundance illustration: relic frozen while relativistic.
# photons at T0 at 410.7/cm^3, critical energy density/h^2 = 10537 eV/cm^3.
for r in [.5,1]:
    n=410.7*2/11*r**3
    print('optional relic r',r,'n/cm3 %.5f mean mass eV for all CDM %.5f'%(n,10537*cdm/n))
# z=2 absolute response, contact included. Local positive-axis series.
z=R(2)
b0,e0=B,D
f=[]
for i in range(3):
    f.append(b0(z)+z.log()*e0(z)+R(0,'1e-125'))
    from flint import arb_poly as P
    t=P([0,1])
    b0,e0=t*b0.derivative()+e0,t*e0.derivative()
k=(f[0]+f[1]/50+3*f[2]/100)/norm
k1=(k+2*A.union(A/(1+z/8)))/(1+A)
u=z+R(49)/16
r=(R(47)/16)/(u+(u*u-(R(47)/16)**2).sqrt())
delta=R.pi()*3/10000*z**3*(z-1)*r**8
dg=delta/(k1*(k1+delta))
for key,v in [('K1',k1),('shift K',delta),('drop G',dg),('fractional drop',dg*k1),('sigmaK',delta/3),('sigmaG',dg/3)]:
    print(key,'%.11g %.11g'%(float(v.lower()),float(v.upper())))
