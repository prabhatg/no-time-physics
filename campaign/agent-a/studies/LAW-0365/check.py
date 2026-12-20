"""Independent Poisson insertion and selection certificate. See check.md."""
from fractions import Fraction as F
from math import factorial
from flint import arb as A, ctx
ctx.prec=224
N=320
def show(x):
    x=A(x)
    D=10**11
    a=int((x*D).lower().floor().unique_fmpz())
    b=int((x*D).upper().ceil().unique_fmpz())
    assert b-a<=2
    return '[%.11f,%.11f]'%(a/D,b/D)
def arb(x):
    return A(x.numerator)/x.denominator
def p(j,m):
    return min(F(1),F(m,j+1))
def samples(L,m):
    wt=(-A(L)).exp()
    a=b=bp=ap=h=0
    for j in range(N+1):
        x=arb(p(j,m))
        y=arb(p(j+1,m))
        a+=wt*x
        b+=wt*x*x
        ap+=wt*y
        bp+=wt*y*y
        h+=wt*max(0,m-j-1)
        wt=wt*L/(j+1)
    tail=wt/(1-A(L)/(N+2))
    assert tail<A('1e-100')
    return tuple(v.union(v+tail) for v in (a,b,ap,bp))+(h,)
print('lambda m mean_rate R excess lower_bound Eshared Efresh B_shifted L_min')
for L in (2,4,8,16,64):
    for m in sorted({1,L//2}):
        a,b,ap,bp,h=samples(L,m)
        r=1+L*(ap-a)/a
        price=b+L*bp-2*m*a
        assert price.overlaps(-m*a-h)
        assert b/a**2-1>(r-1)**2/L
        print(L,m,*map(show,(L*a,r,b/a**2-1,(r-1)**2/L,L**2*b,(L*a)**2,bp,price)))
L=8
m=4
w=[F(L**i,factorial(i)) for i in range(11)]
x=[p(i,m) for i in range(11)]
v=[F(0)]*len(w)
for j,c in [(4,3),(6,-5),(9,2)]:
    v[j]=c/w[j]
def inner(x,y):
    return sum(a*b*t for a,b,t in zip(x,y,w))
t=-2*inner(x,v)/inner(v,v)
print('reflection step',t)
def dif(y,d=1,k=False):
    return sum(f*(b**d-a**d)*(j if k else 1) for j,(a,b,f) in enumerate(zip(x,y,w)))
for tag,c in [('half',t/2),('full',t)]:
    y=[a+c*b for a,b in zip(x,v)]
    assert min(y)>0 and max(y)==1 and all(a>=b for a,b in zip(y,y[1:]))
    assert dif(y)==dif(y,1,True)==0
    assert dif(y,2)<0 if tag=='half' else dif(y,2)==0
    gap=dif(y,2)+dif(y,2,True)
    assert gap==sum(w[j]*(j+1)*(a-b)**2 for j,(a,b) in enumerate(zip(x,y)))>0
    assert dif(y,3)!=0
    f=(-A(L)).exp()
    print(tag,'u(4,6,9)',*[str(y[j]) for j in (4,6,9)])
    print('delta B, triple, B_shifted, price',*[show(arb(z)*f) for z in (dif(y,2),dif(y,3),dif(y,2,True)/L,gap)])
# A sufficient size for a 99% two-sided interval narrower than the midpoint margin.
half=arb(gap)*f/2
width=L+2*m-1
n=A(200).log()*width**2/(2*half**2)
print('launch count (sufficient) full vs base',int(n.ceil().unique_fmpz()))
for nu in (6,8,10,16):
    s=A(nu)**2/L
    penalty=((A(nu-L)**2/L).exp()*(1-(-s).exp())/s).sqrt()
    print('target lambda, coefficient times sqrt(gap)',nu,show(penalty))
# Correlate paired uniforms to counterfeit the two joint readings.
d=[F(0)]*len(y)
d[4]=gap/(5*w[4])
d[9]=-gap/(5*w[9])
for i,v in enumerate(d):
    z=y[i]**2+v
    assert max(0,2*y[i]-1)<=z<=y[i]
assert dif(y,2)+sum(a*b for a,b in zip(w,d))==0
assert dif(y,2,True)+sum(j*a*b for j,(a,b) in enumerate(zip(w,d)))==0
print('counterfeit conditional covariance K=4,9',d[4],d[9])
# Two additional marks probe the factorial second shift
def step2(j): return j*(j-1)*(y[j]**2+d[j]-x[j]**2)
print('counterfeit delta B_doubleplus',show(arb(sum(a*step2(j) for j,a in enumerate(w)))*f/L**2))
# Stronger pair-only counterfeit under arbitrary insertion counts.
for a,b in zip(x,y):assert max(0,2*b-1)<=a*a<=b
print('all shifted pairs feasible, delta mean_doubleplus',
      show(arb(sum(j*(j-1)*c*(b-a) for j,(a,b,c) in enumerate(zip(x,y,w))))*f/L**2))
