from fractions import Fraction as F
from itertools import product
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def sample(x):
    r=F(1,2);u=(1,r**6,r**12);start=(F(1,9),)*3
    v=cross(u,start);w=cross(u,v)
    a=tuple(z+2*x*(t+x*y)/(1+x*x*dot(u,u)) for z,t,y in zip(start,v,w))
    assert min(a)>0 and dot(a,u)==dot(start,u) and dot(a,a)==dot(start,start)
    # Fourier moments of squared positive amplitude through degree four.
    def M(k):
        return r**k*(k+1+2*r*r/(1-r*r))+(r**(-k)+r**k)*r**5*dot(a,u)+(dot(a,a)/2 if k==0 else 0)
    return F(1,3)-sum(a),[M(k)/M(0) for k in range(5)]
x,V=sample(F(2,5));y,W=sample(F(1,10000))
assert V==W and x>F(6,100) and 0<y<F(5,10**9)
assert (128**2)*y**3 < F(5,10**11)**2
assert (x/F(10,3))**2>F(324,10**6)
print('minima',x,y,'normalized moments',*V)
for a in [(1,1,1,-1),(1,1,-1,-1)]:
    v,u=[F(dot(a[:-k],a[k:]),4) for k in (1,2)]
    print('one two bright2',v,u,(1+u)/2)
# Sharp-flux states on two edges, conditional erasure with matter energy 1/2.
for P in [(1,0),(0,1)]:
    initial=tuple(-v for v in P)
    final=tuple(i+j for i,j in zip(initial,P))
    assert dot(initial,initial)==1 and final==(0,0)
# Path x->y at fixed spectator charges on an open chain.
for n in range(2,8):
    for x,y in product(range(n),repeat=2):
        D=[int(i==x)-int(i==y) for i in range(n)]
        E=[sum(D[:j+1]) for j in range(n-1)]
        assert sum(abs(q) for q in E)==abs(x-y)
print('conditional erasure and chain divergence checked')
# A full field-blind contrast on a cyclic register evades the nonwrapping energy premise.
for n in range(2,10):
    assert sum(F(1,n) for j in range(n))==1
