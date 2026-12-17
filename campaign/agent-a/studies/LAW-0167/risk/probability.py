"""Independent finite-window test with exact rational enclosures."""
from fractions import Fraction as F
from itertools import permutations,combinations,product
from math import isqrt
from functools import lru_cache
import z3 as z
S=10**24

def outward(a,b):
    assert a<=b
    return F(a*S//1,S),F(-(-b*S//1),S)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(k,a):return (k*a[0],k*a[1]) if k>=0 else (k*a[1],k*a[0])
def sub(a,b):return add(a,mul(-1,b))
def ratio(a,b):
    assert min(a)>=0 and min(b)>0
    return outward(a[0]/b[1],a[1]/b[0])
def exact(a):return F(a),F(a)
def overlap(a,b):assert a[0]<=b[1] and b[0]<=a[1]
def show(name,q):
    assert q[1]-q[0]<F(1,10**8)
    s=10**11
    print(name,q[0]*s//1,-(-q[1]*s//1),'x10^-11')
def series(x):
    assert 0<=x<=F(1,2)
    # decreasing alternating series, last included term negative
    a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(44))
    return outward(a,a+x**89/89)
pi=sub(mul(16,series(F(1,5))),mul(4,series(F(1,239))))
def atan(x):
    if x>1:return sub(mul(F(1,2),pi),atan(1/x))
    if x>F(1,2):return sub(mul(F(1,4),pi),series((1-x)/(1+x)))
    return series(x)
@lru_cache(None)
def angle(d,r):
    # asin(d/sqrt(r)) / pi
    assert r>d*d
    m=isqrt((S*S*d*d)//(r-d*d))
    assert m*m*(r-d*d)<=S*S*d*d<(m+1)**2*(r-d*d)
    a=(atan(F(m,S))[0],atan(F(m+1,S))[1])
    return mul(1 if d>=0 else -1,ratio(a,pi))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def orthant(v):
    # 3 linear forms in iid standard normals are all positive
    p=exact(F(1,8))
    for a,b in combinations(v,2):
        p=add(p,mul(F(1,4),angle(dot(a,b),dot(a,a)*dot(b,b))))
    return p
def sample(continuous):
    out={''.join(r):exact(0) for r in product('+-',repeat=2)}
    for b,c in product([1,-1],repeat=2):
        if not continuous and (b,c)!=(1,1):continue
        # images, signed endpoint 3 gives the reflection sign
        A=[(1,0,0),(b,b,0),(c,c,c)]
        for order in permutations(range(3)):
            vals=[A[i] for i in order]
            forms=[vals[0]]+[tuple(x-y for x,y in zip(u,v))
                               for u,v in zip(vals[1:],vals)]
            signs=''.join('+' if order.index(i+1)>order.index(i) else '-'
                          for i in [0,1])
            out[signs]=add(out[signs],mul(2*c,orthant(forms)))
    total=exact(0)
    for p in out.values():total=add(total,p)
    return out,total
ep,et=sample(False)
ct,tt=sample(True)
overlap(et,exact(F(5,8)))
overlap(tt,mul(2,angle(1,3)))
overlap(ep['++'],exact(F(1,4)))
overlap(ep['-+'],exact(F(1,8)))
show('pi',pi)
for name,t,d in [('endpoints',et,ep),('whole',tt,ct)]:
    show(name+' pass given initial positive',t)
    show(name+' rejected given initial positive',sub(exact(1),t))
    for k,p in d.items():
        assert 0<ct[k][0]<=ct[k][1]<=ep[k][1]+F(1,10**15)
        show(name+' '+k+' joint',p)
        show(name+' '+k+' given pass',ratio(p,t))
    show(name+' any crossing given pass',ratio(add(d['+-'],d['-+']),t))

# Pair-matched alternative. Lower probability by explicit compact support bounds.
def exp_hi(x):
    # positive series to j=24. Later ratios <= x/25.
    a=b=F(1)
    for j in range(1,25):
        b=b*x/j
        a+=b
    return a+b*x/(25-x)
# Density of bridge-midpoints given the four common endpoints, all in [0,1/2].
assert (2/pi[1])**3 > F(1,100)*exp_hi(F(3,2))**2
assert 2 > F(141,100)**2
pmin=F(141,100)/((2*pi[1])**2*exp_hi(F(5,8))*16)
assert pmin>F(1,900)
effect=2*F(1,10)*F(1,8)*F(1,16)*F(1,900)
print('shift lower bound conditional on initial positivity',effect)
def prove(label,formula):
    s=z.SolverFor('QF_NRA')
    s.add(z.Not(formula))
    ans=s.check()
    print(label,ans)
    assert ans==z.unsat
x,y,p,q,a,b,c=z.Reals('x y p q a b c')
prove('time inversion covariance',z.Implies(z.And(x>0,y>=x,y*q==1),x*y*q==x))
# a,b,c are volume ratios. Product factors are inverted Brownian covariances.
prove('increment covariance',z.Implies(z.And(a>0,a<b,b<c,b*p==1,c*q==1),
                                  c*b*q-c*a*q-b*b*p+b*a*p==0))
prove('peak excludes canonical monotonicity',z.Implies(z.And(a>0,b>a,c>0,c<b),z.Not(c-b==p*p)))
prove('bridge density exponent',z.Implies(z.And(x>=0,x<=F(1,2),y>=0,y<=F(1,2),a>=0,a<=F(1,2)),
                                        2*(a-(x+y)/2)**2<=F(1,2)))
# Definite integral of f_middle(y) min(y,1-y)^2, symmetry about 1/2.
prove('bridge signed volume',2*((z.RealVal(1)/2)**3-2*(z.RealVal(1)/4)**3)/3==z.RealVal(1)/16)
prove('square completion',(x*x+(y+a*x)**2)*(1+a*a)==((1+a*a)*x+a*y)**2+y*y)
