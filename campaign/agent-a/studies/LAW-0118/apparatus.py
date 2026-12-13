"""Independent Cartesian evaluation in outward coordinates and the receiving rest frame."""
from fractions import Fraction as Q
from math import sqrt
from random import Random
def specimen(seed=1182049):
    rng=Random(seed)
    def draw(a,b):return Q(rng.randint(a,b),10**6)
    for i in range(128):
        vals=[]
        for j in range(2):
            if i>=96 and j:
                M=max(Q('1.08'),min(Q('1.36'),vals[0][0]+draw(-4000,4000)))
                z=max(Q(1),min(Q('1.10'),vals[0][1]+draw(-4000,4000)))
            else:M=draw(1080000,1360000);z=draw(1000000,1100000)
            vals.append((M,z,draw(1000000,1002000),draw(750000,1250000)))
        yield vals

class Body:
    def __init__(self,data):
        self.M,z,self.d,self.x=data
        self.en=self.M*(z+1/z)/2
        self.p=self.M*(z-1/z)/2
        self.t=Q(0)
    def hit(self,launch):
        # Intersect x=X+beta*(t-T) with an outgoing light ray x=t-launch.
        beta=self.p/self.en
        h=(self.x+launch-beta*self.t)/(1-beta)
        assert h>self.t and h>launch
        self.x=h-launch
        self.t=h
        return h+self.x
    def bounce(self,launch,e):
        ret=self.hit(launch)
        # Solve for the reflected photon from energy and momentum conservation.
        y=e*(self.en-self.p)/(self.en+self.p+2*e)
        self.en+=e-y
        self.p+=e+y
        assert self.en**2-self.p**2==self.M**2
        return ret,y

def calorimeter(y):
    # Initial mass 2. The rest-square increment is 4y.
    return ((2+y)**2-y*y-4)/4

def terminal(b,launch,eta=1.):
    e=Q(1,40);k=Q(1,100)
    r,y=b.bounce(launch,e)
    start=b.t
    # The latch response is a complete round trip before the fire contact.
    arrival=b.hit(r)
    duration=float(b.t-start)*float(b.M/b.en)
    D=duration/float(r-launch)
    ratio=float((arrival-r)/(r-launch))
    en,p,d=float(b.en),float(b.p),float(b.d)
    E,P=float(b.en+k),float(b.p+k)
    mass=sqrt(E*E-P*P)
    g,u=E/mass,P/mass
    # Center-of-momentum frame. Allow a biased daughter to challenge symmetry.
    Ed=d*(eta+1/eta)/2
    Pd=d*(eta-1/eta)/2
    fp,bp=(mass-Ed-Pd)/2,(mass-Ed+Pd)/2
    assert min(fp,bp)>0
    F,B=fp*(g+u),bp*(g-u)
    De,Dp=g*Ed+u*Pd,u*Ed+g*Pd
    mem=Dp*Dp/De+F+B-p*p/en-float(k)
    err=max(abs(De+F+B-E),abs(Dp+F-B-P),abs(De**2-Dp**2-d*d),
            abs(duration**2-float((arrival-r)*(r-launch))))
    return dict(F=F,B=B,p=Dp,D=D,ratio=ratio,mem=mem,
        en=De,pilot=float(y),pilotImpulse=float(e+y),time=float(arrival),proper=duration,
        before=en,beforeP=p,firstInterval=float(r-launch),error=err,
        matterOnly=Dp*Dp/De-p*p/en)
