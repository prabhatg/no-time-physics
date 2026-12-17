"""Independent rational interval audit. No calls into LAW-0163."""
from fractions import Fraction as Q
import z3 as z

class Box:
    def __init__(self, a,b=None):
        self.lo,self.hi=Q(a),Q(a if b is None else b)
        assert self.lo<=self.hi
    def __neg__(self):return Box(-self.hi,-self.lo)
    def __sub__(self,a):return self+(-a)
    def __rsub__(self,a):return -self+a
    def __add__(self,a):
        a=box(a)
        return Box(self.lo+a.lo,self.hi+a.hi)
    __radd__=__add__
    def __mul__(self,a):
        a=box(a)
        seq=[x*y for x in [self.lo,self.hi] for y in [a.lo,a.hi]]
        return Box(min(seq),max(seq))
    __rmul__=__mul__
    def __truediv__(self,a):
        a=box(a)
        assert a.lo*a.hi>0
        return self*Box(1/a.hi,1/a.lo)
    def __rtruediv__(self,a):return box(a)/self
    def show(self,n=12):
        return '[%d,%d]e-%d'%(self.lo*10**n//1,-((-self.hi)*10**n//1),n)
def box(a):return a if isinstance(a,Box) else Box(a)
scale=10**36
def root(a,n):
    l,r=0,scale*(a//1+1)
    while r-l>1:
        m=(r+l)//2
        if m**n<=a*scale**n:l=m
        else:r=m
    assert l**n<=a*scale**n<r**n
    return Box(Q(l,scale),Q(r,scale))
def atan(x):
    s=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(28))
    return Box(s,s+x**57/57)
pi=16*atan(Q(1,5))-4*atan(Q(1,239))
def atom(A,Z):
    a=root(Q(1,A),3)
    f=Q(Z,A)
    q=1-2*f
    c=a*f*(Z-1)
    return (Q('.093')-Q('.036')*a-Q('.020')*q*q-Q('.00014')*c,Box('.0017')*q,Box('.00055')*f,
            (Q('-1.4')+Q('8.2')*f+Q('7.7')*c)/10000)
