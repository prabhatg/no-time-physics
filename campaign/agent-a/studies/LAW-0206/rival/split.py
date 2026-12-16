from fractions import Fraction as F
from math import prod
from flint import arb as A,ctx
ctx.prec=160
# scaled masses s=32t, momenta x=32Q,y=32R and weights v=1024w.
# bivariate polynomials in x,y. All denominators have positive coefficients.
def plus(*polys):
    out={}
    for P in polys:
        for i,v in P.items():out[i]=out.get(i,0)+v
    return out
def mul(*polys):
    out={(0,0):1}
    for p in polys:
        r={}
        for (a,b),x in out.items():
            for (u,v),y in p.items():
                k=(a+u,b+v)
                r[k]=r.get(k,0)+x*y
        out=r
    return out
def times(*args):return tuple(mul(*c) for c in zip(*args))
def weights(j):return [(8,1024),(32-j,32-j),(32+j,32+j)] if j else [(8,1024),(32,64)]
def rational(j,axis,moment=False):
    p=weights(j)
    den=[mul(*[{(0,0):z,d:1} for d in axis]) for z,w in p]
    num=plus(*(mul({(0,0):w*(z if moment else 1)},*den[:i],*den[i+1:]) for i,(z,w) in enumerate(p)))
    return num,mul(*den)
def read(j):
    x=(1,0);y=(0,1)
    D=rational(j,[x]);E=rational(j,[y])
    C=rational(j,[x,y]);H=rational(j,[x,y],True)
    return [D,C,H,times(C,D[::-1],E[::-1]),times(H,D[::-1],E[::-1])]
def ratio(r,b):
    num,den=times(r,b[::-1])
    assert num.keys()==den.keys() and min(den.values())>0
    err=max(F(abs(num[i]-v),v) for i,v in den.items())
    return err
def validate(j):
    m=weights(j)
    assert sum(w for z,w in m)==1088
    assert sum(F(w,z) for z,w in m)==130
    assert min(z for z,w in m)>=8
def tick(x):
    if isinstance(x,F):return (x.numerator*10**9+x.denominator-1)//x.denominator
    return int((x*10**9).floor().unique_fmpz())
def ar(x):return A(x.numerator)/x.denominator
def selector(j):
    return sum(F(w,1024)/(1+10000*F(s-32,32)**2) for s,w in weights(j))
def emission(j,omega):
    terms=[(A(w)/1024,ar(omega**2-F(s,32))) for s,w in weights(j)]
    return sum(w*y*y.sqrt() for w,y in terms if y>0)
print('j, upper error 1e−9 D C H Camp Hamp, H UV limit, all five under 1%')
best=0
for j in range(1,24):
    validate(j)
    values=[ratio(r,b) for r,b in zip(read(j),read(0))]
    limit=F(j,32)**2/5
    ok=100*max(values)<1
    assert ok or 100*limit>1
    print(j,*map(tick,values),tick(limit),ok)
    if ok:best=j
print('best j',best)
for j in sorted({best,8}):
    print('j, exact t=1 selector baseline split ratio',j,selector(0),selector(j),selector(j)/selector(0))
    print('omega, baseline rival signed relative lower 1e−9, passes 1%')
    for omega in [F(15,16),F(1),F(17,16),F(5,4),F(3,2),F(2)]:
        u=emission(0,omega);v=emission(j,omega)
        d=v/u-1
        assert abs(d)<1/A(100) or abs(d)>1/A(100)
        print(omega,tick(u),tick(v),tick(d),abs(d)<1/A(100))
