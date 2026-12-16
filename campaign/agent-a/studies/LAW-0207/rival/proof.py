from fractions import Fraction as F
from math import prod
import sympy as S
from flint import arb as A,acb as C,ctx
ctx.prec=180
i,j=F(9,4),F(39601,10000)
nodes=[0,-4,i,j]
poles=[20,32,64]
x=S.symbols('x')
R=prod(x-u for u in nodes)/prod(t-x for t in poles)
res=[S.cancel((t-x)*R).subs(x,t) for t in poles]
assert all(r*(-1)**b>0 for b,r in enumerate(res))
A0=-x+res[1]/(32-x)
B0=-res[0]/(20-x)-res[2]/(64-x)
C0=S.cancel(R-A0+B0)
assert not C0.has(x)
print('partial fractions constant',C0,'residues',*res)
def frac(v):return F(str(v))
def side(a):
    def convert(h):return S.cancel(h-h.subs(x,a))
    return [convert(h) for h in (A0,B0)]
def val(y,u):return frac(y.subs(x,u))
def d(y,u):return -frac(y.diff(x).subs(x,u))
for n in (i,j):
    a,b=side(n)
    for q in nodes:
        assert val(a,q)==val(b,q)
    assert val(a,-1)!=val(b,-1)
    assert all(d(y,n)>0 for y in (a,b))
    print('n, A and B extra derivatives, X0, X4, A-B at -1',n,d(a,n),d(b,n),val(a,0)/n,val(a,-4)/(n+4),val(a,-1)-val(b,-1))
def arb(x):return x if isinstance(x,A) else A(str(x))
def log(tag,*v):
    a=[int((z*10**14).floor().unique_fmpz()) for z in v]
    print(tag,*a)
def quad(fun,u):
    z=C.integral(fun,0,u,abs_tol=1e-28,rel_tol=1e-28)
    assert z.imag.contains(0) and z.real.rad()<A("1e-22")
    return z.real
def secant(n,s):
    n,s=map(arb,(n,s))
    def kernel(y,analytic):
        b=1-y*y
        if not b.real>0 or not (4-n*b).real>0 or not (4-s*b).real>0:return C('nan')
        return 4*y*y/b/(4-n*b)/(4-s*b)
    return quad(kernel,(A(4)/5).sqrt())/A.pi()**2
def triangle(n,a,b):
    n,a,b=map(arb,(n,a,b))
    def integrand(v,analytic):
        z=(a*a-b*b)*(1-v)+n*v
        c=1-b*b*v*(1-v)
        k=(4*n*c-z*z).sqrt(analytic=analytic)
        def atan(u):return ((1+1j*u).log(analytic=analytic)-(1-1j*u).log(analytic=analytic))/(2j)
        return 2*(atan((2*n*v-z)/k)+atan(z/k))/k
    return quad(integrand,1)
z0=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)])
def coef(m,mu):
    n=m*m
    c=A(0)
    for a,b,k in [(mu,mu,0),(mu,F(1),1),(F(1),F(1),2)]:
        if a+b>=m:continue
        I=triangle(n,a,b)
        assert abs(I-triangle(n,b,a))<A("1e-22")
        phase=arb((n-(a+b)**2)*(n-(a-b)**2))
        c+=(2 if k==1 else 1)*(8*I/z0/4**k)**2*phase.sqrt()**3/(64*A.pi()*arb(m)**3)
    return c
if __name__=='__main__':
    print('all decimal ticks 1e-14')
    E=1/A(100)
    for m in (F(3,2),F(199,100)):
        n=m*m;U=secant(n,n);K=secant(n,0)
        assert abs(triangle(n,0,0)-2*(arb(m)/2).asin()**2/arb(n))<A("1e-21")
        log('baseline '+str(m)+' d, free secant0',U,K)
        h=lambda r:4*r/((arb(n)+4)*r-arb(n))
        l=5/A(6);mid=(1+l)/2
        h1=h(l);lo=h(mid);hi=(1+h1)/2
        assert 1<lo<hi<h1
        log('one upper, two lower and upper',h1,lo,hi)
        a,b=side(n)
        for mu in (F(1,2),F(1,4)):
            p=coef(m,mu)/arb(2-m)
            J=p/E-U
            log('mu '+str(mu)+' width ratio, excess d needed',p/U,J)
            if m==F(3,2):
                assert J<0
                continue
            assert J>0
            threshold=J/h1
            log('X0 ceiling, raw F(0) tolerance, free F relative',threshold,threshold*arb(n),threshold/K)
            x0=2*J/(lo+hi)
            aa=p/(U+x0*lo);bb=p/(U+x0*hi)
            assert aa>E>bb
            log('two-node X0 X4 worst best ratios',x0,x0*mid,aa,bb)
            slope1,slope2=map(arb,(d(a,n),d(b,n)))
            fac=2*J/(slope1+slope2)
            ra=p/(U+fac*slope1);rb=p/(U+fac*slope2)
            assert ra>E>rb
            log('joint factor, A B width ratio',fac,ra,rb)
            log('A B shared excess F(0), F(-4), difference at -1',fac*arb(val(a,0)),fac*arb(val(a,-4)),fac*arb(val(a,-1)-val(b,-1)))
            md=F(3,2)
            deep=coef(md,mu)/arb(2-md)
            for y in side(i):assert deep/(secant(i,i)+fac*arb(d(y,i)))<E
