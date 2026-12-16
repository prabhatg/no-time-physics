from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import z3 as z
from flint import arb as A, ctx
ctx.prec=180

# Enumerate the finite null points for the six-dimensional form.
# Check the transvection construction independently at every such point.
def quad(v):
    return v[0]**2-sum(x*x for x in v[1:])
def move(P,t,p,swap=False):
    b,y,c=P
    if swap: b,c=c,b
    u=tuple((x+b*a)%p for x,a in zip(y,t))
    d=c-(quad(tuple(x+a for x,a in zip(y,t)))-quad(y)-quad(t)+b*quad(t))*pow(2,-1,p)
    if swap: return (d%p,u,b)
    return (b,u,d%p)
def norm_vector(q,p):
    v=(q+1)*pow(2,-1,p)%p
    return (v,(v-1)%p,0,0)
def switch(y,v,d,p):
    return tuple((b-a)*pow(d,-1,p)%p for a,b in zip(y,v))
for p in [3,5,7]:
    count=0
    zero=(0,0,0,0)
    partners=0
    for y in product(range(p),repeat=4):
        for b,c in product(range(p),repeat=2):
            if (2*b*c+quad(y))%p or (b,c,y)==(0,0,zero): continue
            count+=1
            P=(b,y,c)
            if c==p-1:
                partners+=1
                assert move(P,switch(y,zero,c,p),p,True)==(0,zero,p-1)
            if c==0:
                for ix,sgn in product(range(4),[1,-1]):
                    T=move(P,tuple(sgn*int(j==ix) for j in range(4)),p)
                    if T[2]:break
                assert T[2]
                P=T
            b0,y0,c0=P
            R=move(P,switch(y0,norm_vector(-2*c0,p),c0,p),p,True)
            assert R[0]==1
            assert move(R,switch(R[1],zero,1,p),p)==(1,zero,0)
    assert p**5/2<count<4*p**5 and partners==p**4
    print('p, null points, companions per point, ordered frames',p,count,partners,count*partners)
# Independent CRT check for the diagonal count.
def solutions(n,x):
    squares=Counter(i*i%n for i in range(n))
    vals=Counter({0:1})
    for sign in [1,-1,-1,-1]:
        nxt=Counter()
        for a,u in vals.items():
            for b,v in squares.items():nxt[(a+sign*b)%n]+=u*v
        vals=nxt
    return vals[x%n]
for p in [3,5,7,11,13]:
    for m in range(1,p):
        for sign in [1,-1]:
            count=solutions(2*m*p,2*sign*m)
            assert count==solutions(2*m,0)*solutions(p,2*sign*m)
            assert count<=solutions(2*m,0)*2*p**3
print('Both diagonal signatures and CRT lift counts verified for m < p through 13')
# Norm-two vectors Y congruent to X=(2,1,1,0) and X dot Y = 2+p^2 m.
# Compare enumeration in orthogonal coordinates, including integral decoding.
for p in [3,5,7]:
    L=[]
    for m in range(1,9):
        k=p*m
        n=k*k+4*m
        count=0
        for y in range(-isqrt(n),isqrt(n)+1):
            if (n-y*y)%2:continue
            r=(n-y*y)//2
            for x in range(-isqrt(r),isqrt(r)+1):
                d=isqrt(r-x*x)
                if d*d!=r-x*x:continue
                a=k-x
                bplus=k-2*x
                if (bplus+y)%2:continue
                w=(a,(bplus+y)//2,(bplus-y)//2,d)
                assert quad(w)==-2*m
                Y=tuple(e+p*t for e,t in zip((2,1,1,0),w))
                assert quad(Y)==2 and 2*Y[0]-Y[1]-Y[2]==2+p*p*m
                count+=1+(d!=0)
        L.append(count)
    print('possible partner sums by m=1..8, p',p,L)
def reject(tag,*cs):
    s=z.Solver();s.add(*cs);answer=s.check()
    print(tag,answer)
    assert answer==z.unsat
a,b,c,u=z.Reals('a b c u')
reject('boost angle exclusion',a>=2,b>=2,a>=c,c>=a/2,b>=u,u>=b/2,
       a*b-c*u+c*u*(16/b)<=3*a)
# First test with t=component in X-rest, normalizer factors absorbed.
reject('tile normalization',a>0,u>0,(2*u)*((8/a-1/u)/u-(4/a-1/u)/u)!=8/a)
for alpha in [Q(1,4),Q(1,16)]:
    e=8*Q(6,5)-9-alpha
    assert e>0
    print('low exponent, mean budget growth, middle budget gain',alpha,e,e-2*Q(1,5))
pi=A.pi()
lam=16*A.const_catalan()/(pi**3*A(4).zeta())
F=3/(pi*A.const_catalan())
# Exact unweighted expected mass contribution, divided by the raw density λ,
# angular/orbit coefficient π² F and the moment factor (3/2)^3.
for p in [3,5,7]:
    n=sum(1 for y in product(range(p),repeat=4) if quad(y)%p==0)
    V=(p-1)*p**4+p*n-1
    x=A(p)**(A(6)/5)
    ratio=2*x**8*A(p)**(-A(1)/16)/(V*p**4)
    print('p, scaled expected turn coefficient',p,ratio.str(11))
assert lam>0 and F>0
