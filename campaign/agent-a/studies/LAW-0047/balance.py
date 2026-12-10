"""External ledger audit using just light-cone components and tabulated pulse records."""
from fractions import Fraction as F
import csv

def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def key(x):return x['case'],x['way'],x['i']

pulses={key(q):q for q in rows('pulses')}
cases={r['case']:r for r in rows('cases')}
routes={r['case']:r for r in rows('routes')}
for c,r in routes.items():
    e,p=map(F,[r['E'],r['P']])
    assert e*e-p*p==144 and F(r['delta_P'])==-2*p==-F(r['counter_delta'])

for row in rows('energy'):
    a=pulses.pop(key(row))
    k=cases[row['case']]
    f=F(k['D'])
    ishome=a['way']=='H2X'
    ok=int(a['received'])
    if ishome:
        outward=F(a['release'])<=F(routes[a['case']]['H'])/2-F(k['M'])*(3 if f==2 else 4)
    else:outward=F(a['i'])<=F(routes[a['case']]['A'])
    shift=1/f if outward else f
    # A left ray emitted by the traveller carries (E-P)/m times its local energy
    # on the outward leg. A right ray from home is redshifted on capture there.
    ray=6 if ishome else 6*shift
    assert F(row['home_ray_E'])==ray
    if ok:assert F(row['local_hit_E'])==6*shift
    else:assert row['local_hit_E']=='-' and int(k['gate'])
    assert F(row['stored_E'])==2*ray*(1-ok) and F(row['stored_P'])==0
    assert int(row['vertices'])==1+2*ok+int(k['gate'])*(2+ok)
    for j in ('E','P'):
        assert F(row['supply_'+j])==sum(F(row[name+'_'+j]) for name in ('waste','absorbed','stored'))
    for name in ('supply','waste','absorbed','stored'):
        assert F(row[name+'_E'])>=abs(F(row[name+'_P']))
assert not pulses
print('Independent energy ratios, pulse balances and counterweight impulses agree.')
