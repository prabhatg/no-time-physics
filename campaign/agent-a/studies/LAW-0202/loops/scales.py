from math import comb,factorial
from fractions import Fraction as F
from flint import ctx,arb as A
ctx.prec=192
def lo(x):return int(x.lower().floor().unique_fmpz())
def hi(x):return int(x.upper().ceil().unique_fmpz())
def ticks(x,u=10**12):return lo(x*u),hi(x*u)
# convolution of two square-lattice return counts
def count(m):
    return sum(comb(2*m,2*j)*comb(2*j,j)**2*comb(2*m-2*j,m-j)**2 for j in range(m+1))
r=128
v=sum(F(count(j),8**(2*j+1)) for j in range(1,r+1))
assert A.pi()**2<10
u=v+F(10,64*r)
print('free adjacent 1e-12',(v*10**12).__floor__(),(u*10**12).__ceil__())
assert u<F(1,32)
def phase(I):
    c=((1+(I/(I+4)).sqrt())/2).sqrt()
    t=(1+3*c)/4
    assert 0<t<1 and (1-t)*(I+4)>A(3)/8
    return -t.log()/4
def crossing(e):
    for k in range(0,19):
        if e*2**k>1:
            assert e*2**(k-1)<1
            return k
    return 19
q=A(1)/8
for n in [0,1,2,28,86,233,466]:
    fine=phase(9/q+A(n)/16)
    coarse=phase(16/q+A(n)*A.pi()**2/8)
    assert fine>coarse
    print('floor 1e-12 and first k',n,*ticks(fine),crossing(fine),*ticks(coarse),crossing(coarse))
    for k in range(0,19):
        print('energy',n,k,*ticks(fine*2**k))
    for beta in [A(0),A(8)]:
        if n or beta>0: print('compact',n,int(beta.unique_fmpz()),*ticks(phase(9*beta+A(n)/16)))
old=-(1-3*(1-(-q/32).exp())/8).log()/4
print('old q=1/8',*ticks(old),crossing(old))
# The rotational argument of LAW-0201 with the weaker uniform exponent.
e=phase(9/q+A(466)/16)
l=A(1)/2000
assert e>l and (4*l).exp()<2
alpha=l/2
def U(j):return 160*alpha.exp()*factorial(j+3)/alpha**(j+4)
for k in [64,72,80,88,120]:
    a=A(1)/2**k
    assert 4*a<alpha
    R=(4*a)**4*U(4)/24
    err=4*R*9**4/(2*a*a)
    tune=81*(2*a*a*U(2)+R)
    print('squared error tuning upper 1e-24',k,hi(err*10**24),hi(tune*10**24))
    if k>=88:
        assert err<A('1e-10') and tune<A('1e-18')
        for m in [A('1.50'),A('1.99')]:
            for P in [1,2]:
                x=m*m+P*P
                assert 1<x-err<x+err<9
                print('pole',k,int((m*100).unique_fmpz()),P,
                      ticks((x-err).sqrt())[0],ticks((x+err).sqrt())[1])
# Lower bound from the reverse-loop activity vs quenched prediction.
for name,C in [('test',A(1)/1024),('vertex',A('1.746582784e-9'))]:
    for k in range(12,21):
        a=A(1)/2**k
        price=(8+a*a).log()
        d=C/(2*a*a)
        # Wilson expectation lower bound >= e^(-length*price)/2 for a single loop species
        margin=d-price-A(2).log()/4
        assert margin>0 or margin<0
        print('perimeter',name,k,*ticks(price),*ticks(d),int(margin>0))
