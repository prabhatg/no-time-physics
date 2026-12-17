"""All pass/fail margins are rational upper bounds. Benchmarks are scales, not data."""
from fractions import Fraction as F
from math import log,asinh,pi
gref={10:.87752011,20:.773473587,40:.695846289,80:.633458066}
mset=[10,20,40,80]
Nset=[1,32,1024,10000,30000,100000,300000,1000000,10000000]
print("k=1/m N c cappedAmplitude n=t/k localBound L=128Bound localBenchmark zeroBenchmark certifiedBelow1e-15")
for k in mset:
    m=1/k
    e=2*asinh(m)
    z=31.473*e/(2*1.495585*gref[k]**2)
    ref=z*(.1*e)**3/(6*pi**2)
    for N in Nset:
        c=F(49*N,8*k**4)
        print(k,N,'%.8g'%float(c),end=' ')
        if c>=1:
            print('no contraction')
            continue
        n=N//2600
        A=49*(1+c)/(1-c)
        B=F(8*9*4*128,3)*(1+N)*(1+F(N,k*k))/(1-c)
        W0=9*(N+1)
        W=min(W0,A*F(31,40)**n+B*F(1,2)**(N//3100))
        print('%.8g %d %.8g %.8g %.8g %.8g'%(float(A),n,float(W),float(W*128**3),ref,z),W<F(1,10**15))
        if k==80 and N==10**6:
            assert W<F(1,10**40) and W*128**3 < F(432,10**37)
            assert A<67 and B<3*10**12
# explicit finite analytic controls on coarse constants
def exp_bounds(x):
    t=F(1);s=t
    for j in range(1,40):
        t*=x/j;s+=t
    return s,s+t*x/40/(1-x/41)
assert exp_bounds(F(12))[0]>1+F(80**2*100,6)
assert exp_bounds(F(47,10))[0]>101
assert exp_bounds(F(26,100))[0]>F(40,31)
assert exp_bounds(F(7,10))[0]>2
assert F(7,10*3100)<F(14,10**4)-F(304,100*2600)
assert F(1,2*16**2)+F(1,3*16**3)-F(1,2*128**2)*F(128,127)-F(2,4000)>F(14,10**4)
# sinh(x)/x <= 1/(1-x²/6)
assert (F(33,40)/(1-F(33,400)**2/6))**2<F(69,100)
print('analytic constants checked')
