"""Fixed central proper time, high-density ratio of expected cover counts."""
from flint import arb as A,ctx
import mpmath as mp
ctx.prec=180;mp.mp.dps=45
L=32
# g=1/((1+y)^2 sqrt(h(y))). Solve g^2 (1+y)^4 h(y)=1.
from math import comb
h=[A(3*(-1)**j)/(2*j+3) for j in range(L)]
k=[sum(comb(4,i)*h[j-i] for i in range(min(j,4)+1)) for j in range(L)]
g=[A(1)]
for n in range(1,L):
    g.append(-sum(g[i]*g[j]*k[n-i-j] for i in range(n) for j in range(min(n,n-i+1)))/2)
assert abs(g[1]+A(17)/10)<A('1e-40')
for j in [0,1,2,4]:
    if not j:print('zero limit',1,1,1,1,1);continue
    z=A(j).sqrt()/10;t=z.tan()
    # Cauchy at |y|=1/4, |g|<3
    b=4*t*t
    tail=3*b**L/(1-b)
    ratio=(t/z)*(sum(2*a*t**(2*n)/((2*n+1)*(2*n+2)) for n,a in enumerate(g))+A(0,tail.upper()))
    clock=(3*(1-z/t)/(z*z)).sqrt().sqrt()
    v=mp.sqrt(j)/10;T=mp.tan(v)
    def f(x):
        if abs(x)<mp.mpf('1e-17'):return 1-x/T
        return (1-x/T)/(1+x*x)**2/mp.sqrt(3*(x-mp.atan(x))/x**3)
    ref=2/v*mp.quad(f,[0,T/2,T])
    assert abs(A(str(ref))-ratio)<A('1e-19')
    assert ratio.sqrt()>clock>1 and z.cos()<1
    print('quarter units',j,'link mean, sqrt, clock, dimensionless link/clock, screen',*[v.str(13) for v in (ratio,ratio.sqrt(),clock,ratio.sqrt()/clock,z.cos())])
