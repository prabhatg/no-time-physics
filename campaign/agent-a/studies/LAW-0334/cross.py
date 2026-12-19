"""Post-reveal rational audit including a counterfeit outside the stated class."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import hashlib
import reveal as r
from bound import interval,weights,dot
assert hashlib.sha256(Path('reveal.py').read_bytes()).hexdigest()=='7d679c264937bc81889988ca12c4a9ddd54fcfd2bd92c26032f359d1b73042aa'
assert Path('blind.dat').read_text()==''.join(r.lines())
rows=[tuple(map(Q,z.split())) for z in r.lines()]
for n in range(3,7):
    x,g,h=zip(*rows[:n]);w=weights(x)
    def E(spec):
        return sum(m*prod(t/(t+b) for t in x) for m,b in spec)
    assert dot(w,g)==r.a+E(r.tensor)+E(r.scalar)
    assert dot(w,h)==r.a+3*E(r.tensor)/4
    assert sum(map(abs,w))==prod(Q(2**i+1,2**i-1) for i in range(1,n))
    for error in [0,Q(1,100000),Q(1,1000)]:
        lo,hi=interval(rows[:n],error)
        assert lo<=r.a<=hi
    print('truth',n,r.a,'tail',E(r.tensor),E(r.scalar))
def fake(z):return r.a*(1-prod(1-z/t for t in x))
for z,G,H in rows:
    assert fake(z)==r.a
    assert G==fake(z)+r.f(r.tensor,z)+r.f(r.scalar,z)+r.poly(r.Cg,z)
    assert H==fake(z)+3*r.f(r.tensor,z)/4+r.poly(r.Ch,z)
print('sixth-degree contact',fake(Q(0)),fake(Q(1,64)),r.a)
def twins(x):
    for a,y,b,z,c in [(0,Q(12,11),Q(4,11),1,4),(Q(1,2),Q(2,3),4,Q(11,12),Q(3,2))]:
        Y=y*x/(x+b)
        yield a+Y+z*x/(x+c),a+3*Y/4
for x in [Q(1),Q(4),Q(1,4)]:
    A,B=twins(x);assert (A==B)==(x!=Q(1,4))
    print('two-scale twins',x,A,B)
