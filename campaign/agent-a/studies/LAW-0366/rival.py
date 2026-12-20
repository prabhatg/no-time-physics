"""Reversible parity interaction. No sampling or primary evaluator."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial, prod
from flint import arb as A, ctx
ctx.prec = 192

def p(k):
    return min(Q(1), Q(4, k+1))

def delta(r,k):
    return sum((-1)**(r-i)*comb(r,i)*p(k+i) for i in range(r+1))

def enumerate_gate(r):
    signs = tuple(product([-1,1],repeat=r))
    parity = tuple(map(prod,signs))
    W = [[1+a*b for b in parity] for a in parity]
    for i,row in enumerate(W):
        assert sum(row)==2**r
        assert all(W[j][i]==v for j,v in enumerate(row))
        assert sum(v*y for v,y in zip(row,parity))==2**r*parity[i]
        for n in range(1,r):
            for sub in combinations(range(r),n):
                counts = {}
                for w,y in zip(row,signs):
                    key=tuple(y[j] for j in sub)
                    counts[key]=counts.get(key,0)+w
                assert all(c==2**(r-n) for c in counts.values())
    # local contrast when two unflagged background counts are b and c
    for b,c in product(range(9),repeat=2):
        val=sum(prod(x)*(p(b+x.count(1))+p(c+x.count(-1))) for x in signs)
        assert val == delta(r,b)+(-1)**r*delta(r,c)
    print('order',r,'configurations',len(signs),'subsets',2**r-2,'all exact')
def ball(q):
    return A(q.numerator)/q.denominator
def prob(l,k):
    return A(-l).exp()*l**k/factorial(k)

B=64
def law(l):
    # geometric domination from first omitted term
    tail = prob(l,B)/(1-A(l)/(B+1))
    return [prob(l,k) for k in range(B)],tail
def kernel(r,l,c):
    # Shared component H~Pois(c), two independent remainders of mean l-c.
    wh,th = law(c)
    wi,ti = law(l-c)
    values=[ball(delta(r,k)) for k in range(2*B)]
    # |delta_r|<=2^r, also r=0
    q=sum(h*sum(w*v for w,v in zip(wi,values[k:]))**2 for k,h in enumerate(wh))
    return q+A(0,(th+2*ti)*4**r)
def display(name,x):
    assert x.rad()<A('1e-19'), x
    print(name,x.str(13))
base=kernel(0,8,4)+2*kernel(0,8,2)-3*kernel(0,8,0)-8*kernel(1,8,0)
assert base>0
display('reference canonical uniform lag one per site',base)
for r in (4,6):
    enumerate_gate(r)
    F=kernel(r,4,2)
    G=kernel(r,4,0)
    assert F>0 and G>0
    shift=prob(8,r)*(F+G)/4**r
    display('Pr(active count)',prob(8,r))
    display('F2',F)
    display('F0',G)
    display('shift at +1',shift)
    display('relative shift',shift/base)
    display('positive parity total',base+shift)
    display('opposite parity total',base-shift)
    assert base>shift and shift>0
# Exploratory stronger rival. A second rank compensates the uniform lag-one score.
def mode(r,cosine):
    return prob(8,r)*(kernel(r,4,2)+cosine*kernel(r,4,0))/4**r
k4=A(1)/4
k6=-k4*mode(4,1)/mode(6,1)
assert k6>-1 and k6<0
assert (k4*mode(4,1)+k6*mode(6,1)).contains(0)
display('k6 matching uniform lag one',k6)
contrast=k4*mode(4,-1)+k6*mode(6,-1)
display('staggered lag-one shift',contrast)
assert not contrast.contains(0)
# At q=pi the grand canonical first-chaos multiplier is zero.
staggered=kernel(0,8,4)-2*kernel(0,8,2)+kernel(0,8,0)
display('reference staggered lag one',staggered)
display('relative staggered shift',contrast/staggered)
# Finite canonical extension. Iterated Bernoulli average of the mixed differences.
def pair(N,p0,r,cvals):
    p0=ball(p0)
    vals=[ball(delta(r,k)) for k in range(N+1)]
    coeff=[]
    for n in range(N,-1,-1):
        a=sum((-1)**(n-i)*comb(n,i)*v for i,v in enumerate(vals))
        coeff.append(comb(N,n)*a**2)
        vals=[(1-p0)*x+p0*y for x,y in zip(vals,vals[1:])]
    # coeff indexed in reverse
    def evaluate(c):
        z=ball(c)-p0**2
        v=A(0)
        for a in coeff:
            v=v*z+a
        return v
    return [evaluate(c) for c in cvals]
L=64
N=8*L
def finite(r):
    a,b=pair(N-r,Q(1,2*(L-1)),r,[Q(1,4*(L-1)),Q(0)])
    w=ball(comb(N,r)*Q(1,L)**r*Q(L-1,L)**(N-r))/4**r
    return w*(a+b),w*(a-b)
u4,v4=finite(4)
u6,v6=finite(6)
k6L=-k4*u4/u6
display('L64 order4 uniform shift',u4)
display('L64 k6 matching uniform',k6L)
display('L64 staggered tuned shift',k4*v4+k6L*v6)
assert -1<k6L<0 and k4*v4+k6L*v6<0
