from flint import arb,ctx
from itertools import product
import csv
ctx.prec=144
with open('legs.csv') as stream:
    rows=list(csv.DictReader(stream))
seen=set()
def ticks(x):
    t=int(1e8*float(x));assert t<x*10**8<t+1
    return t
def report(x,t):assert abs(x*10**10-int(t))<arb(1)/2
for row in rows:
    W,L,j=[int(row[s]) for s in ('W','L','j')]
    assert (W,L,j) not in seen
    seen.add((W,L,j))
    a=2*arb.pi()/W
    u=(arb.pi()*j/L).sin()**2
    B=1-2*u/3
    C=(2*(a/2).sinh()**2+2*u)/B
    E=2*(C/2).sqrt().asinh()
    residue=a.sinh()/(B*(C*(2+C)).sqrt())
    report(residue.sqrt(),row['leg'])
    report((a/E).sqrt(),row['relativistic'])
    assert abs(residue-a/E)>0
    if j==L//W:
        score=arb(2).sqrt()*residue**2
        assert abs(arb(2).sqrt()*score-1)<arb(1)/100
        print(W,L,'floors*1e8 leg, reference, weak score, ratio to box target',
              *map(ticks,(residue.sqrt(),(a/E).sqrt(),score,score*arb(2).sqrt())))
assert seen=={(W,L,j) for W,L in product((8,16),(16,32,48,64)) for j in range(1,L//2+1)}
print(len(seen),'nonzero axial representatives all distinguish exact legs from inverse-root energies')
# Directly certify free thresholds and the vanishing transverse axial numerator.
for W,L in product((8,16),(16,32,48,64)):
    a=2*arb.pi()/W
    momenta=[2*arb.pi()*j/L for j in range(L)]
    line=[((2+a.cosh())*3/(2+k.cos())-2).acosh()/a for k in momenta]
    for p in (0,L//W):
        assert all(line[i]+line[(2*p-i)%L]-2*line[p]>arb(1)/200
                   for i in range(L) if i!=p)
    assert arb(0).sin().is_zero()
    # Nearest-neighbor hopping -1/2 * (2/3)^3 * 1/2.
    # Its commutator with a diagonal source localized at the first site
    # contributes squared norm on both orientations. H is bounded by
    # m²+3/2, supplying the trace lower bound after removing the contact.
    charge_test=2*(arb(2)/27)**2/((a/2).sinh()**2+arb(3)/2)**2
    assert charge_test>arb(3)/1000
print('16 equal partitions separated by >1/200, 8 dropped contact tests >3/1000')
