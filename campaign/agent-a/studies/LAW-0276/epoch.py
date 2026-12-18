"""Read only the previous selected raw records. No new random histories."""
from flint import arb as A, ctx
from pathlib import Path
import csv
ctx.prec=200
def emit(tag,*args):print(tag,*(x.str(12) if isinstance(x,A) else x for x in args))
rows=[p for p in csv.DictReader(Path('hits.csv').open()) if int(p['seed'])==1275 and .65<=float(p['omega'])<=.75]
b=[A(p['beta']) for p in rows]
assert len(b)==17 and all(A('.1')<x<A('.3') for x in b)
post=A(7)/8*(A(4)/11)**(A(4)/3)
dr=A('.5')*post/(1+A('3.046')*post)
recomb=dr/(1+A(3401)/A(1091))
sr=(1680/(72*A.pi())).sqrt()
# Recompute using the exact unperturbed two-component cone polynomial in conformal time:
# a = C eta(1+d eta/eta*), d=(sqrt(1+a/aeq)-1)/2
from math import comb,factorial
d=((1+A(3401)/A(1091)).sqrt()-1)/2
# H*^4 V = 4pi/3 [(1+2d)/(1+d)]^4 * integral (a/a*)^4(1-x)^3 dx
HV=4*A.pi()/3*((1+2*d)/(1+d))**4*sum(A(comb(4,j))*d**j*6*factorial(4+j)/factorial(8+j) for j in range(5))/(1+d)**4
sc=1/(3*HV.sqrt())
caps=[A(7)/86/sr,dr/sr,recomb/sc]
safe=A('.00784')
emit('fractions per beta radiation recombination',sr,sc)
emit('beta maxima pre post last',*caps)
assert caps[2]<safe and caps[2]<min(caps[:2])
emit('confirmation hits beta min max, min/max relative to last',len(b),min(b),max(b),min(b)/caps[2],max(b)/caps[2])
for p in sorted(rows,key=lambda p:float(p['beta'])):
    emit('row beta launch recombination omega q10',*[p[i] for i in ['row','beta','early','recomb','omega','q10']])
for p in [A(1),A('.1'),A('.01')]:
    emit('uniform upper, fraction allowed by all gates',p,caps[2]/p)
z=A('.65')/(safe*sr)
emit('fixed dust+radiation standard deviations, Gaussian tail upper',z,((z/A(2).sqrt()).erfc())/2)
L=A('.95');r=A('1.01')
# First-exit bound for exact and grid-integrated volumes up to N=0.
for step in [A(0),A(1)/256,A(1)/128,A(1)/64]:
    factor=sr*(A('4.5')*step).exp()
    u=L/(safe*(1+L)*factor)
    logrange=A(192)+2*step+(280/(1-L)**2).log()
    assert logrange<22000*r.log()
    upper=44000*(-u*u/(2*r)).exp()
    emit('step, factor, min excursion, log volume span cap, union bound',step,factor,u,logrange,upper)
    assert upper<A('1e-80')
    if step==A(1)/128:assert factor<A('2.824') and u>22
emit('necessary late rms gain at least (.30 target, optimistic reference coefficient)',A('.3')/(sr*safe))
# Early diagnostics apply to the same amplitude, not three independent draws.
for mn,mx in [('.15','.50'),('.10','.60')]:
    prob=A('.10')/((1+A(1)/3400)*(A(mx)-A(mn)))
    emit('flatness-calibrated total scalar fraction in [.65,.75]',mn,mx,prob)
emit('early scalar fraction cap at a=1e-9 and recombination',81*3400*A('1e-36')/A('.1'),A(81)*10/1091**3)
emit('22 excursion per-slab two-sided reflection via Mills',4*r.sqrt()/(22*(2*A.pi()).sqrt())*(-A(22)**2/(2*r)).exp())
assert 4*r.sqrt()/(22*(2*A.pi()).sqrt())*(-A(22)**2/(2*r)).exp()<A('13e-105')
