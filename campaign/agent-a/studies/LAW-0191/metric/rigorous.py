from fractions import Fraction as F
from math import factorial
def moments(N,u):
    y=N*(1-u)
    # Terms y^j/j! times Beta(j+k+1,N+1). Tail after 128 bounded geometrically.
    def moment(k):
        t=sum(y**j*factorial(k+j)*factorial(N)/(factorial(j)*factorial(k+j+N+1)) for j in range(129))
        return t,t+2*y**129/factorial(129)
    v,V=moment(0)
    return [(moment(k)[0]/V,moment(k)[1]/v) for k in range(1,5)]
for N in (1,2,4,8,32):
    split=1 if N<8 else 16
    grid=[moments(N,F(51*i,10000*split)) for i in range(split+1)]
    mx=[]
    for up,lo in zip(grid,grid[1:]):
        a,b,c,d=[x[0] for x in lo]
        A,B,C,D=[x[1] for x in up]
        if N!=32:
            mx.append(B/a**2)
            assert 2*B<3*a*a
        else:
            a/=2;A/=2
            b=(b-4*A*A)/2;B=(B-4*a*a)/2
            c=(c-18*A*B)/2
            assert a>0 and b>0 and c>0
            d=(D-32*a*c-36*b*b)/2
            mx.append(d)
            assert d<F(-254,10000000)
    print('full N',N,'B/A² upper' if N!=32 else 'half eighth upper',float(max(mx)))
