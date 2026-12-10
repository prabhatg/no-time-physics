"""Unscored, finite comparison on a triangle and a delayed cartridge choice."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

S=F(3,5)
# Phase units are quarter turns. A,B,C and the oriented links AB,BC,CA.
grid=range(4)
loops={k for k in product(grid,repeat=3) if sum(k)%4==0}
potentials={((b-a)%4,(c-b)%4,(a-c)%4) for a,b,c in product(grid,repeat=3)}
assert loops==potentials and len(loops)==16
print('Triangle assignments 64. All 16 closed triples can be written as node differences.')
# A controller can generate link differences on demand without three physical clocks.
assert (2,2,0) in loops

def cues():
    for row in product(range(5),repeat=3):
        if sum(row)==4: yield tuple(F(i,4) for i in row)

strategies=list(product((1,0,-1,0),repeat=3))
results=defaultdict(list)
for a,b in product(cues(),repeat=2):
    # a and b are conditional cue probabilities for equally likely control and active.
    # Guess the more likely cartridge given the cue.
    g=sum(map(max,a,b))/2
    optimum=S*(2*g-1)
    best=0
    for r in strategies:
        # Real component of each phase. Two quadratures recover the dot product.
        control=S*sum(x*y for x,y in zip(a,r))
        active=S*sum(x*y for x,y in zip(b,r))
        effect=abs(control-active)/2
        assert effect<=optimum
        best=max(best,effect)
    assert best==optimum
    results[g].append(best)
print('best_guess conditional_pairs max_half_difference')
for g,x in sorted(results.items()):
    assert min(x)==max(x)
    print(g,len(x),max(x))
assert sum(map(len,results.values()))==225
print('Compared',225*len(strategies),'settings. A post-choice analyzer with full access can reach',S)
# Route-dependent controller at the final reader, even after a perfectly private departure.
assert (S-(-S))/2==S

# Later analyzer responds differently at a fixed cue. For each weighted
# difference a*r0-b*r1 maximize over the vertices of the constrained square.
def limit(x,y,d):
    vertices=[(1,1),(-1,-1),(1,1-2*d),(1-2*d,1),(-1,-1+2*d),(-1+2*d,-1)]
    return max(x*r-y*t for r,t in vertices)
n=0
for a,b in product(cues(),repeat=2):
    v=sum(abs(x-y) for x,y in zip(a,b))/2
    for d in [F(0),F(1,10),F(1,4),F(1,2),F(1)]:
        best=S*sum(limit(x,y,d) for x,y in zip(a,b))/2
        assert best==S*(v+(1-v)*d)
        if d==F(1,10) and v==F(1,2):assert best==F(33,100)
        n+=1
print('Sharp later analyzer bound verified at',n,'distribution and response combinations.')
# Independent sign cue. Filtering on the cue can fake a contrast
# even with exactly matched *mean* transmissions and a fixed reader.
control=(F(1),F(1,5))
active=control[::-1]
assert sum(control)/2==sum(active)/2==S
means=[(x-y)/2 for x,y in (control,active)]
assert means==[F(2,5),-F(2,5)]
print('Independent cue. Equal mean transmission',S,'but half-difference',(means[0]-means[1])/2)
