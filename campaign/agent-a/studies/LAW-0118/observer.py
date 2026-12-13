"""Observer input is one arm's calorimeter code or an erasure. No timing interface."""
from fractions import Fraction as Q
from math import isqrt
E=Q(1,40)
K=Q(1,100)
guard=Q(1,10000)
RES=10**16
class I:
    def __init__(self,a,b=None):
        self.l=Q(a);self.h=Q(a if b is None else b)
        assert self.l<=self.h
    def __add__(self,x):
        x=box(x);return I(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,x):return self+-box(x)
    def __rsub__(self,x):return box(x)+-self
    def __mul__(self,x):
        x=box(x)
        if self.l>=0 and x.l>=0:return I(self.l*x.l,self.h*x.h)
        v=[a*b for a in (self.l,self.h) for b in (x.l,x.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def reciprocal(self):
        assert self.l>0
        return I(1/self.h,1/self.l)
    def __truediv__(self,x):return self*box(x).reciprocal()
    def __rtruediv__(self,x):return self.reciprocal()*x
    def sqrt(self):
        def low(y):return isqrt(y.numerator*RES**2//y.denominator)
        return I(Q(low(self.l),RES),Q(low(self.h)+1,RES))
    def meet(self,a,b):return I(max(self.l,a),min(self.h,b))
    def width(self):return self.h-self.l
    def endpoints(self):return (float(self.l),float(self.h))
    def inside(self,y):return self.l<=y<=self.h
def box(a):return a if isinstance(a,I) else I(a)

def clip(poly,b,c,side):
    # side*(H+b W-c) >= 0
    vals=[side*(h+b*w-c) for h,w in poly]
    ans=[]
    for j,(p,v) in enumerate(zip(poly,vals)):
        q,u=poly[j-1],vals[j-1]
        if v*u<0:
            ans.append(tuple((u*x-v*y)/(u-v) for x,y in zip(p,q)))
        if v>=0:ans.append(p)
    assert ans
    return ans

class Arm:
    def __init__(self):
        self.n=0
        self.restart()
    def restart(self):
        self.j=0;self.total=I(0)
        # After one lost first reflection U becomes U+.05. M does not change.
        self.poly=[(h,w) for h,w in ((1,Q(7,10)),(Q(4,3),Q(7,10)),(Q(4,3),Q(11,10)),(1,Q(11,10)))]
    def add(self,code):
        self.n+=1
        if code is None:
            assert self.n==1
            self.restart()
            return
        self.total+=I(Q(5*code-1,500000),Q(5*code+6,500000))
        self.j+=1
        S=self.j*E
        h=S/self.total
        self.poly=clip(clip(self.poly,2*S,h.l,1),2*S,h.h,-1)
    def bounds(self):
        h,w=(I(min(v),max(v)) for v in zip(*self.poly))
        M=(h.sqrt()/w).meet(Q(108,100),Q(136,100))
        U=(h/w-2*(self.n-self.j)*E).meet(Q(108,100),Q(1496,1000))
        return M,U
    def predict(self,unprobed=False,eta=I(1)):
        M,U=self.bounds()
        d=I(1,Q(1002,1000))
        U+=2*E*(1 if unprobed else 1+self.n)
        V=M*M/U
        A=U+2*K
        z=(A/V).sqrt()*eta
        F=(A-d*z)/2
        B=(V-d/z)/2
        pe=d*(z-1/z)/2
        # Before fire -> daughter + two photons. Use energy balance for the memory reduction.
        mem=2*M*M/(U+V)-2*d/(z+1/z)
        return dict(F=F,B=B,p=pe,mem=mem,D=U/M,ratio=U/V)
    def uncertainty(self):
        return self.predict()['F'].width()+self.predict(True)['F'].width()

def decision(arms,eta=I(1)):
    x,y=arms
    p,q=[x.predict(initial,eta)['F']-y.predict(initial,eta)['F'] for initial in (False,True)]
    label=1 if min(p.l,q.l)>guard else -1 if max(p.h,q.h)<-guard else 0
    return label,p,q
def choose(arms):
    if min(a.j for a in arms)<2:return int(arms[1].j<arms[0].j)
    return int(arms[1].uncertainty()>arms[0].uncertainty())
