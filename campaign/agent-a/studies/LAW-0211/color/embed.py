from z3 import Ints, Reals, Solver, unsat, sat
from collections import Counter
from itertools import product
a,b,c,d,n=Ints('a b c d n')
def test(name,expect,*args):
    s=Solver();s.add(*args);v=s.check();assert v==expect
    print(name,v)
test('tower',unsat,a==2*d,b==2*c,a+b==9,c+d==9)
test('nine additional q1',sat,a==2*d,b==2*c,a+b==18,c+d==9,a==0)
test('pack boundary',unsat,4*(6+a)+b+12*c<66,4*a+b+12*c>=42)
test('promotion',unsat,4*(64+11+3+6+5)+(64+22+2+10)<22*n,n<21)
x,y,t=Reals('x y t')
test('zero high inverse',unsat,x>0,t>0,y<=0,x-y*t==0)
# Scalar endomorphisms span charges only in 3Z.
S={-3,0,3}
assert {s-t for s in S for t in S}=={-6,-3,0,3,6}
for weights in [(9,9),(18,9)]:
    one,two=weights
    hits=[(p,q) for p,q in product(range(one+1),range(two+1))
          if p==2*(two-q) and one-p==2*q]
    print('residue traces',weights,len(hits))
    assert bool(hits)==(one==2*two)
# Enumerate old neutral and charged triplets separately by threshold,
# plus k=5 new equal-mass charged groups, excluding quark partners.
def packs(counts):
    c=Counter({0:1})
    for k in counts:
        out=Counter()
        for u,v in c.items():
            for i in range(0,k+1,3):
                out[u+i//3]+=v
        c=out
    return c
D=packs([64,11,5])
S=packs([64,84-62,62,2,10])
for h in [0,1]:
    outcomes=Counter()
    for d,f in D.items():
        for s,g in S.items():
            beta=4*(6+d)+(12*h+s)-66
            outcomes[(beta>0)-(beta<0)]+=f*g
            assert (beta<0)==(4*d+s+12*h<42)
    print('quark partner switch',h,'negative zero positive total',
          outcomes[-1],outcomes[0],outcomes[1],sum(outcomes.values()))
