import csv
import json
import math
from common import table

measured=json.load(open('observed-refsdal.json'))
checks=[]
for r in csv.DictReader(open('refsdal-input.csv')):
    for obs in ('delay','ratio'):
        y=measured[obs]
        m,mlo,mhi=float(r[obs]),float(r[obs+'_minus']),float(r[obs+'_plus'])
        l,h=m-mlo,m+mhi
        a,b=y['value']-y['minus'],y['value']+y['plus']
        checks.append(dict(model=r['model'],observable=obs,predicted=m,pred_lo=l,pred_hi=h,measured=y['value'],meas_lo=a,meas_hi=b,
                           signed_residual=m-y['value'],interval_overlap=int(max(l,a)<=min(h,b)+1e-12)))
table('refsdal-checks.csv',checks)

u=[]
for rho in (0,.75):
    s=math.sqrt(.25*(.03**2+.04**2-2*rho*.03*.04)+.003**2)
    u.append(dict(logflux_reference_sd=.03,logflux_lensed_sd=.04,correlation=rho,logdelay_sd=.003,conditional_logH_sd=s))
table('sensitivity.csv',u)

# Exact dimensionless witness, independent of the sky solver.
from fractions import Fraction as Q
w=[]
for label,q,h in [('one',Q(4,5),Q(72)),('two',Q(9,10),Q(81))]:
    # Dimensionless units absorb a fixed distance-shape constant, c and conversion of angles.
    d=1/h
    for i,(f,mu) in enumerate(zip([Q(1,4),Q(2,3),Q(7,5)],[Q(5),Q(2),Q(3)])):
        w.append(dict(world=label,image=i+1,sheet=float(q),H0=float(h),distance_factor=float(d),delay=float(d*q*f),abs_lensed_flux=float(mu*h*h/q**2),unlensed_flux=float(h*h)))
table('invariance-witness.csv',w)
assert all(a['delay']==b['delay'] and a['abs_lensed_flux']==b['abs_lensed_flux'] and a['distance_factor']!=b['distance_factor'] for a,b in zip(w[:3],w[3:]))
