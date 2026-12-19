"""S5 contour scalar in a common diagonal SU(3) field. No stochastic integrals."""
from functools import lru_cache
from collections import Counter
from math import comb, factorial
from itertools import permutations,product
from flint import arb as A,ctx
ctx.prec=200
def show(*xs):print(*(v.str(11) if isinstance(v,A) else v for v in xs))
f=A(1)/10
sig=-(1-3*f/2).log()
mass=lambda l:-(A(4).bessel_i(l+2)/A(4).bessel_i(2)).log()
e=2*mass(1)
show('fixed count tension, Poisson tension, two masses, rb',sig,3*f/2,e,2*mass(2),e/sig)
# Conditional-count vs Poisson average, including nontrivial intensity
for n in [1,10,100]:
    v=sum((-A(n)).exp()*A(n)**i/factorial(i)*(1-3*f/2)**i for i in range(400))
    assert abs(v-(-3*f*n/2).exp())<A('1e-45')
    show('N fixed mixed',n,(1-3*f/2)**n,v)
def add(x,y):return x[0]+y[0],x[1]+y[1]
F=[(1,0),(0,1),(-1,-1)]
star=lambda x:(-x[0],-x[1])
vars=F+list(map(star,F))
zero=(0,0)
@lru_cache(None)
def sym(l,n):
    if l<0:return Counter()
    if not n:return Counter({zero:1}) if l==0 else Counter()
    row=sym(l,n-1).copy()
    for x,v in sym(l-1,n).items():row[add(x,vars[n-1])]+=v
    return row
L=15
H=[sym(l,6)-sym(l-2,6) for l in range(L+1)]
def dim(l):return (l+1)*(l+2)**2*(l+3)//12
for l,g in enumerate(H):
    assert sum(g.values())==dim(l)
    # Fourier evaluation at a generic diagonal vs Gegenbauer generating function.
    # coefficient recurrence from logarithmic derivative
    def ev(x):return ((x[0]*A(3)+x[1]*A(7))*A.pi()/19).cos()
    val=sum(v*ev(x) for x,v in g.items())
    if not l:seq=[A(1)]
    else:seq.append(sum(seq[l-j]*(sum(ev((j*p,j*q)) for p,q in vars)-2*int(j%2==0)) for j in range(1,l+1))/l)
    assert (val-seq[l]).contains(0)
# All expectations are permutation and conjugation invariant.
obs=[[zero],[(1,0)],[zero]+[(1,-1)]*3,[(1,0),(2,0)]]
def canonical(x):
    y=sorted([*x,0]);u=y[1]-y[0];v=y[2]-y[1]
    return min(u,v),max(u,v)
@lru_cache(None)
def chars(i,l):
    c=Counter()
    for x,m in H[l].items():
        for y in obs[i]:c[canonical(add(x,y))]+=m
    return c
@lru_cache(None)
def cosine(K,h):return (2*A.pi()*(h%(3*K))/(3*K)).cos()
@lru_cache(None)
def flux(K,s,t):
    i,j=t;x=(0,i,i+j)
    return 1-f+f*sum(cosine(K,s*(sum(x)-3*y)) for y in x)/3
def run(K,R,logrow=True):
    hits=Counter(min(R,j+K)-max(0,j) for j in range(1-K,R))
    assert sum(k*v for k,v in hits.items())==K*R
    @lru_cache(None)
    def row(t):
        g=A(1)
        for s,v in hits.items():g*=flux(K,s,t)**v
        return g
    u,b,c=[row(canonical(x)) for x in [(1,0),(1,-1),(2,0)]]
    if K==1:
        assert (u-(1-3*f/2)**R).contains(0) and (u-c).contains(0) and (b-1).contains(0)
    V3=min(-u.log(),e);V6=min(-u.log(),-c.log(),e)
    if logrow:show('static K R raw3 rawRoot rawDouble V3 V8 V6',K,R,-u.log(),-b.log(),-c.log(),V3,0,V6)
    if not logrow:return -u.log()
    for T in [1,4,16,64,256]:
        P=2*(R+T)
        a=[(-P*mass(l)).exp() for l in range(L+1)]
        tail=2*dim(L+1)*(-P*mass(L+1)).exp()
        assert 4*(A(2)/(L+4))**P<A('.5')
        @lru_cache(None)
        def coeff(t):return row(t)**T
        def moment(i):
            val=sum(a[l]*sum(m*coeff(t) for t,m in chars(i,l).items()) for l in range(L+1))/len(obs[i])
            return val+A(0,tail.upper())
        z=moment(0)
        w,h,s=[moment(i)/z for i in [1,2,3]]
        assert z>0 and w>0 and h>0 and s>0 and tail/min(w,h,s)<A('1e-20')
        if K==1:
            assert (w-s).contains(0) and (h-1).contains(0)
        show('K R T N P bare3 bare8 bare6 charged3 charged8 charged6',K,R,T,R*T,P,u**T,(1+3*b**T)/4,(u**T+c**T)/2,w,h,s)
        if T==1 and R==1:
            show('small bare log ratios',K,((1+3*b)/4).log()/u.log(),((u+c)/2).log()/u.log())
for K in [1,16]:
    for R in [1,2,4,6,8,9,10,12,16,20,24,32]:run(K,R)
    for R in range(1,65):
        val=run(K,R,False)
        if val>e:
            show('first integer screened',K,R,run(K,R-1,False),val)
            break
for k in range(1,8):
    pairs=sum(all(x<y for x,y in seq) for seq in product([(0,1),(1,0)],repeat=k))
    assert pairs==1
    print('independent blocks',k,pairs,2**k)
for k in range(1,9):
    cnt=sum(all(i<j for i,j in zip(v,v[1:])) for v in permutations(range(k)))
    assert cnt==1
    print('chain',k,cnt,factorial(k))
for j in [129,130,131]:show('pair hierarchy',j,A(2)**(-j))
for j in [33,34,35]:show('chain hierarchy',j,1/A(factorial(j)))
