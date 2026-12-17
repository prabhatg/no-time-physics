"""Exact independent checks for the two path arguments."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb, factorial
import sys
rate=F(sys.argv[1] if len(sys.argv)>1 else '1/40000')
# conditional shift and inherited contour margin
for B in [9,17]:
    h=1/(6*B+256*F(20,27))
    v=h*h/2/(1-h*h/12)
    assert 9*v<1 and F(151,100)/(1-9*v)<2
    delta=h-6*B*v-256*F(20,27)*v/(1-9*v)
    assert delta>F(1714,10**6)
    q=(1+1/(1+delta))/2
    assert q<F(19983,20000)
    print('B', B,'pair loss beats 17/20000')
print('step loss 17/80000')
assert F(17,80000)/8>rate and rate>=F(1,40000)
x=F(1,8192)
assert sum(F(7,10)**j/factorial(j) for j in range(5))>2
r=13*F(7,10)/3000+2*x*F(3001,3000)
assert r<F(328,100000)
assert F(34,10000)-F(328,100000)==F(12,100000)
R=8000000000
assert F(12*R,100000)>F(7,10)*40
assert rate*R*2/3000>F(7,10)*190
assert F(24,2**40)+F(302*R**4,100*2**190)<F(1,100)
assert 1+sum(F(6)**i/factorial(i) for i in range(1,8))>108*F(151,100)
assert F(256**2*320**2,108**2)*F(100,151)**4>256*(108+257)
assert F(151,100)**3*108**2<41000
print('Sufficient depth',R,'threshold 1/100')
# Explicit path probabilities, counts and cosine attenuation by
# direct permutations. No sampling or dummy matching.
for R in range(2,6):
    mass=Counter()
    words=Counter()
    factors=Counter()
    def visit(x,p,w):
        if max(x)==R:
            key=tuple(x)
            mass[key]+=p
            words[key]+=1
            diff=sum(w[i]!=w[i+1] for i in range(0,len(w)-2,2))
            factors[key]+=F(19983,20000)**diff
            return
        for i in range(3):
            y=x.copy()
            y[i]+=1
            visit(y,p*F(y[i],len(w)+3),w+[i])
    visit([0]*3,F(1),[])
    assert sum(mass.values())==1 and len(mass)==3*R*R
    for key,p in mass.items():
        t=sum(key)-R
        l=R+t
        assert p==F(2*R,l*(l+1)*(l+2))
        assert factors[key]/words[key]<=F(79983,80000)**((t+3)//4)
    for t in range(0,R):
        assert sum(n for k,n in words.items() if sum(k)==R+t)==3*comb(R+t-1,t)*2**t
    print('R',R,'all words',sum(words.values()),'classes',len(mass))
# Marked loops. Directly count ordered cyclic words, including
# periodic ones, versus open words joined by the marked substring.
# Here T_01 and T_12 are the marked edges with unit weight.
D=[[2,1,4],[3,2,1],[1,3,2]]
v=[0,0,1]
for n in range(2,10):
    total=0
    for p in product(range(3),repeat=n):
        loop=p+p
        wt=1
        for i in range(n): wt*=D[loop[i]][loop[i+1]]
        j=sum(loop[i:i+3]==(0,1,2) for i in range(n))
        l=sum(loop[i:i+2]==(0,1) for i in range(n))
        assert j*j<=l*l
        total+=j*wt
    assert total==n*v[0]
    v=[sum(v[k]*D[k][i] for k in range(3)) for i in range(3)]
print('Marked traces equal open words at lengths 2 through 9')
# -log(1-x) <= x/(1-x). Exponential marking at s=e<3
assert 256*F(2,106)<5
assert F(151,100)**2*108**2/256<104
print('Exponential marking prefactor below 104, log cost below 5')
