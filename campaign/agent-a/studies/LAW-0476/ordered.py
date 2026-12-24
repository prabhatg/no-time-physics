"""Exact ordered counterexample, including the full unconditional flag-count law."""
from itertools import product,combinations
from fractions import Fraction as F
from math import comb
from scipy.stats import beta,binom
import z3 as z
N=3
words=list(product(range(2),repeat=N))
def test(rates):
    kdist=[F(0)]*4
    onH=[F(0)]*4
    wins=F()
    for a,b,c in product(words,repeat=3):
        eq=[i for i in range(N) if a[i]==b[i]]
        for k,p in rates[len(eq)]:
            for subset in combinations(eq,k):
                weight=p/(512*comb(len(eq),k))
                kdist[k]+=weight
                if a==b==c:onH[k]+=64*weight
                wins+=weight*sum(i not in subset and a[i]!=b[i] for i in range(N))
    score=wins/(N*F(3,4))
    assert score==F(2,3) and sum(i*x for i,x in enumerate(kdist))==F(3,4)
    print('score, K law, H law',score,*kdist,'/',*onH)
    return kdist,onH
one=F(1)
r=[[(0,one)],[(0,F(2,5)),(1,F(3,5))],[(0,F(3,5)),(2,F(2,5))],
   [(1,F(3,5)),(3,F(2,5))]]
p,H=test(r)
assert p==[F(1,2),F(3,10),F(3,20),F(1,20)] and H==[0,F(3,5),0,F(2,5)]
assert sum(p[k]*k*(k-1)/6 for k in range(4))==F(1,10)
# Only e and score fixed: opposite endpoint all nonempty on H.
r[1]=[(1,one)]
r[2]=[(1,one)]
r[3]=[(0,one)]
assert test(r)[1][0]==1
e,l=z.Reals('early late')
s=z.Solver()
s.add(e>=0,e<=1,l>=0,2*l<=1-e,(e/2+l)*4/3>=z.Q(11,15))
assert s.check()==z.unsat
print('ordered match to 11/15 unsat')
print('N p power q pair-power upper-f-at-2000')
for n in range(1,5):
    m=2/3+1/(3*(2*n-1)); q=(n-1)/(4*(2*n-1))
    print(n,'%.7f %.7f %.7f %.7f %.7f'%(m,binom.sf(2079,3000,m),q,binom.sf(230,3000,q),
                                            3*n*(beta.ppf(.95,2001,1000)-2/3)))
print('H cutoff <=2: for global floor, matched rival, deficit, exact ordered mimic')
print(*['%.8f'%binom.cdf(2,40,x) for x in [.25,.30,.0075,0]])
print('global e=1/4 mixture at 1500 wins: upper fraction of target blocks')
print(*['%.6f'%((beta.ppf(.95,1501,1500)-.5)/(2/3+1/(3*(2*n-1))-.5)) for n in range(1,5)])
