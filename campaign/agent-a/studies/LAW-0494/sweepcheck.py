"""Independent bound and delayed-copy calculations, Python stdlib."""
from math import sin,pi,expm1,sqrt,floor,ceil,exp
from fractions import Fraction as F
def sinc(t):return sin(t)/t if t else 1.
cases=0
for L in range(1,18):
    for j in range(1,7*L):
        q=F(j,7); x=q%1
        for a in range(floor(q)+1):
            for b in range(ceil(q),L+1):
                if b==a: continue
                h=b-a
                assert (q-a)*(b-q)>=h*x*(1-x)
                for theta in (pi/(2*L),pi/(4*L)):
                    loss=theta**2*float((q-a)*(b-q))*sinc(theta*h/2)**2
                    assert loss+1e-13>=4*float(x*(1-x))*sin(theta/2)**2
                    cases+=1
print('two-point extremal checks',cases)
d=3.9e-6;c=299792458;dt=5.391247e-44
theta=2.207e-25*c*c*2*pi*dt/6.62607015e-34
r=-expm1(-9.8*6.37e6/c**2)
print('c*r %.10g m/s'% (c*r))
for v in (.1,.21,.25,.3,1.,300.,30000.):
    L=round(c/v); x=L*r%1
    k=ceil(d/(c*dt*sqrt(L*L-1)))
    assert L*theta<pi/2
    loss=4*x*(1-x)*sin(theta/2)**2
    rate=loss/(L*dt)
    # equal-time independent, cross-time delayed copy, uniform medium
    cost=4*r*(1-r)*sin(theta/2)**2*k*L
    print('v %.6g L %d q %.9g sharp rate %.9g/s Cmax20 %.8g lag %.8g s copy cost %.8g'%(c/L,L,L*r,rate,exp(-20*rate),k*L*dt,cost))
# A label is (site,layer). Check same-layer uniqueness and telescoping.
for L in (2,5,11):
    for k in (1,2,4):
        for n in range(20):
            assert len({(i-k*s,n-k*L*s) for s in [0,1] for i in range(10)})==20
        for N in range(1,30):
            x={(n//L,n) for n in range(N)}
            y={(n//L-k,n-k*L) for n in range(N)}
            assert len(x-y)==len(y-x)==min(N,k*L)
print('delayed copy margins and cancellations checked')
