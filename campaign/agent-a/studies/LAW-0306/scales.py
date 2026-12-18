from math import ceil,pi,sqrt
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=180
def exact(x):
    # Joint ordered-pair integrals via the alternating series for both weights.
    # E[w^i y^j] for y>=w on ordered pair = E[(w/y)^i] E[y^(i+j)]
    # y ~ Beta(4,2), w/y ~ Beta(2,2).
    t=F(x)
    m=lambda i:F(6,(i+2)*(i+3))
    n=lambda i:F(20,(i+4)*(i+5))
    b=[(-t)**i*(i+1) for i in range(24)]
    E=t**24*25
    v=sum(a*m(2*i) for i,a in enumerate(b))
    p=sum(a*b[j]*m(2*i)*n(2*(i+j)) for i,a in enumerate(b) for j in range(24))
    # even number of terms gives lower partial sum, each factor lies in [0,1].
    lo=p/(10*(v+E)**2);hi=(p+2*E)/(10*v**2)
    return v,lo,hi
for m in [0,1,2,4,16,100]:
    a=A(1+2*m).sqrt()
    nu=1/(2*a.sqrt())
    E=-(2*nu).log()
    assert abs(E-A(1+2*m).log()/4)<A('1e-40')
    print('SJ m E S',m,E.str(10), (2*(1+E.tanh()**2).sqrt()).str(10))
for k in [1,2,4,8,16]:
    v=F(1,2)+F(9,16*k);cross=F(15,16*k)
    D=4*(v-cross);assert D==2-F(3,2*k)
    E=-(A(D.numerator)/(2*D.denominator)).log()
    print('split k D E',k,D,E.str(10))
q=F(1,10)
assert q*(-2*(F(1,7)+F(10,21))+4*F(3,10))==-F(2,525)
second=F(1,3)*(2*F(1,7)*F(1,5)+2*F(3,70)*F(1,30))
print('second covariance',second,second-q*q)
_,lo,hi=exact('0.04')
print('q lower upper',float(lo),float(hi))
for n in [128,2048]:
    var=(2*q*(1-q)+4*(n-2)*(second-q*q))/(n*(n-1))
    for factor in [1,2]:
        runs=[ceil(25*var*factor/(q-b)**2) for b in [lo,hi]]
        assert runs[0]==runs[1]
        print('events references SE_128 runs total_tags',n,factor-1,'%.10g'%sqrt(var*factor/128),runs[0],runs[0]*factor*n)
coef=4*pi*6.67430e-11/299792458**5
print('focusing t for 1 m, 1 km, required IL^2, L at 1e12','%.12g %.12g %.12g %.12g'%(coef*1e12,coef*1e18,.04/coef,sqrt(.04/(coef*1e12))))
