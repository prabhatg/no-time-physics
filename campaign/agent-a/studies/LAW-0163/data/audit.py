"""Exact decimal-input interval arithmetic. No machine floating point."""
from fractions import Fraction as F
from math import isqrt
import z3

class I:
    def __init__(self,a,b=None):
        self.lo=F(a)
        self.hi=self.lo if b is None else F(b)
        assert self.lo<=self.hi
    def __repr__(self):
        return '['+str(self.lo)+','+str(self.hi)+']'
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __add__(self,x):
        x=asI(x)
        return I(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return x+(-self)
    def __mul__(self,x):
        x=asI(x)
        p=[a*b for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=asI(x)
        assert x.lo*x.hi>0
        return self*I(1/x.hi,1/x.lo)
    def __contains__(self,x):
        x=asI(x)
        return self.lo<=x.lo and x.hi<=self.hi
    def outer(self,n=12):
        d=10**n
        return '[%d,%d]e-%d'%(self.lo*d//1,-((-self.hi*d)//1),n)

def asI(x):return x if isinstance(x,I) else I(x)
def cubert_inv(a):
    d=10**24
    lo,hi=0,d
    while hi-lo>1:
        j=(hi+lo)//2
        if j**3*a>d**3:hi=j
        else:lo=j
    assert lo**3*a<=d**3<hi**3*a
    return I(F(lo,d),F(hi,d))

def sqrt(x):
    def floor(a):
        n=10**24
        u=isqrt((a*n**2)//1)
        assert u**2<=a*n**2<(u+1)**2
        return F(u,n)
    return I(floor(x.lo),floor(x.hi)+F('1e-24'))

def charges(a,z):
    c=cubert_inv(a)
    u=F(z,a)
    v=1-2*u
    w=c*(z-1)*u
    return [F('.093')-F('.036')*c-F('.020')*v*v-F('.00014')*w,
            I('.0017')*v,I('.00055')*u,(F('-1.4')+F('8.2')*u+F('7.7')*w)/10000]

def mix(*pairs):
    assert sum(f for f,q in pairs)==1
    return [sum(f*q[j] for f,q in pairs) for j in range(4)]

Ti=mix((F('.90'),charges(48,22)),(F('.06'),charges(27,13)),(F('.04'),charges(51,23)))
Pt=mix((F('.90'),charges(195,78)),(F('.10'),charges(103,45)))
Fe=charges(56,26)
SiO=mix((F(28,60),charges(28,14)),(F(32,60),charges(16,8)))
E=mix((F(1,3),Fe),(F(2,3),SiO))
Delta=[a-b for a,b in zip(Ti,Pt)]
for label,values in [('Ti',Ti),('Pt',Pt),('Fe',Fe),('silica',SiO),('Earth',E),('difference',Delta)]:
    print(label,*(a.outer() for a in values))

# Unit 1e-18/yr for all clock slopes, including shape velocity.
rcal=F('-6.8')
kopt=F('-6.95')
est=rcal/kopt
alpha=I(rcal-15,rcal+15)/kopt
kc=F('-8.78')
kq=F('.002')
Cs=I(-99,37)
mu_summary=I(-80,64)
prior=I(-4,32)
eta=I('-7.6e-15','4.6e-15')
print('calibration',est,'alpha range',alpha,'Cs',Cs,'quark prior',prior)
print('mu reconstructed summary center from rounded ingredients',-31-kc*est+14)
print('published marginal windows',I('-1.2','3.2'),mu_summary,eta)
assert 0 in alpha and 0 in Cs and 0 in eta and 0 in prior and 0 in mu_summary
def intersection(*bounds):
    return I(max(x.lo for x in bounds),min(x.hi for x in bounds))

def charges_effect(q,r):
    # d_g/d_e=r, d_mq=d_dm=d_me=0, normalized d_e=1
    return r*(1-q[0]-q[1]-q[2])+q[3]
for label,r,d in [('EM',0,F('1e-5')),('strong',36,F('1e-8'))]:
    mu=(1-F('.048')+F('.0017'))*r+F(63,93800)
    quark=-r
    cs=kc+mu-kq*quark
    assert est*cs in Cs and est*mu in mu_summary and est*kq*quark in prior
    window=intersection(alpha,Cs/cs) if not quark else intersection(alpha,Cs/cs,prior/(kq*quark))
    print(label,'ratio mu Xq Cs',mu,quark,cs,'predicted mu Xq Cs',est*mu,est*quark,est*cs)
    print('plug-in velocity',est/d,'raw intersect alpha',window,'velocity',window/d)
    P=charges_effect(Pt,r)
    T=charges_effect(Ti,r)
    for name,source in [('Earth',E),('Fe',Fe),('silica',SiO)]:
        S=charges_effect(source,r)
        num=S*(T-P)
        den=S*(T+P)/2
        sign=1 if num.lo>0 else -1
        cap=eta.hi if sign>0 else -eta.lo
        assert den.lo>0 and (sign*num).lo>0
        # Exact eta = d² num/(1+d² den).
        limit=sqrt(I(cap)/(sign*num-cap*den))
        obs=d*d*num/(1+d*d*den)
        print(label,name,'numerator',num.outer(),'eta',obs.outer(25),'|d_e| cap',limit.outer(16))
        assert obs in eta and d<limit.lo
        unit=num/(1+den)
        assert unit.hi<eta.lo or unit.lo>eta.hi
        assert not (sign<0 and label=='strong')
# Independent witnesses. Unknown scale and composition directions remain invisible.
def check(name,expected,*args):
    solver=z3.Solver()
    solver.add(*args)
    result=solver.check()
    print(name,result)
    assert result==expected
v,d,b,m,p,c,z=z3.Reals('velocity d_e mu_response mass charge_Ti charge_Pt charge_Earth')
def Q(x):return z3.RealVal(str(x))
check('uncoupled clock rolls at m=0',z3.sat,m==0,v!=0,d==0,b==0,p==0,c==0,z==0)
check('central calibration no charge contrast',z3.sat,m==0,d*v==Q(est),p==c,z!=0,(p-c)*z==0)
check('nonzero source and contrast cannot hide',z3.unsat,p!=c,z!=0,(p-c)*z==0)
check('same optical reading, distinct mu',z3.sat,v==1,d*v==Q(est),b*v==3,b*v!=d*v)
check('all three nulls allow motion',z3.sat,m==0,v==1,d*v==0,b*v==0,(p-c)*z==0)
# Embedding of a simultaneous cancellation in the actual weak-force model.
# d_mhat=d_delta=d_g. d_me=d_g+c_p d_e. Thus d_mu=0 and d_Xq=0.
cp=F(63,93800)
S0=E[3]+E[2]*cp
print('source-null d_g per d_e',(-S0).outer())
assert 0 not in Delta[3]+Delta[2]*cp and kc*est in Cs
print('source-null predicted Cs',kc*est)
for d in [F('1e-5'),F('1e-8')]:
    # An illustrative Friedmann test at a declared round H, separate from clock cuts.
    kin=(est*F('1e-18')/d/F('7e-11'))**2/3
    print('illustrative kinetic fraction',d,kin)
