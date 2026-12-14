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
def alloy(*p):
    return tuple(sum(x[i]*w for w,x in p)/sum(w for w,x in p) for i in range(4))
Be,Ti,Al=atom(9,4),atom(48,22),atom(27,13)
T=alloy((90,Ti),(6,Al),(4,atom(51,23)))
P=alloy((90,atom(195,78)),(10,atom(103,45)))
E=alloy((30,atom(56,26)),(28,atom(28,14)),(32,atom(16,8)))
pairs=[(T,P),(Be,Ti),(Be,Al)]
for name,b in zip('Be Ti Al T P Earth'.split(),[Be,Ti,Al,T,P,E]):
    print(name,*[q.show() for q in b])
d=Q('0.000016')
A=Q(136,139)*Q('1e-18')
H=Q('7e-11')
omega=Q('.7')
cp=Q(9,13400)
K=(A/H/d)**2
print('K',Box(K).show(18),'1+w',Box(2*K/3/omega).show(18))
def B(body,r):return r*(1-sum(body[:3]))+body[-1]
def eta(i,j,r,d0=d):
    e,u,v=[B(a,r) for a in (E,i,j)]
    return d0**2*e*(u-v)/(1+d0**2*e*(u+v)/2)
mn,mx=Q('-7.6e-15'),Q('4.6e-15')
def allowed(x): return mn<=x.lo<=x.hi<=mx
def excluded(x): return x.hi<mn or x.lo>mx
for name,r in [('EM',Box(0)),('universal',137*pi/12),('rounded',Box(36))]:
    mu=Q('.9537')*r+cp
    kc=(Q('-8.78')+mu+Q('.002')*r)/Q('-6.95')
    print(name,'r',r.show(),'mu/A',mu.show(),'C/Y',kc.show())
    print('eta T-P Be-Ti Be-Al',*[eta(i,j,r).show(25) for i,j in pairs])
    assert (allowed if name=='EM' else excluded)(eta(T,P,r))
    if name=='EM':assert kc.lo==kc.hi==Q(117643,93130)
# Quadratic coefficients of numerator minus a target times denominator.
def coeff(u):
    a,b,c=[1-sum(body[:3]) for body in (E,T,P)]
    f,g,h=[body[3] for body in (E,T,P)]
    m=b-c-u*(b+c)/2
    n=g-h-u*(g+h)/2
    return (a*m,a*n+f*m,f*n-u/(d*d))
def roots(u):
    a,b,c=coeff(u)
    dis=b*b-4*a*c
    assert a.lo>0 and dis.lo>0
    w=Box(root(dis.lo,2).lo,root(dis.hi,2).hi)
    return [(-b-w)/(2*a),(-b+w)/(2*a)]
a,b,c=coeff(0)
# Denominator positivity from its own discriminant (coeff(0)-coeff(1)).
a,b,c=[x-y for x,y in zip(coeff(0),coeff(1))]
assert a.lo>0 and (b*b-4*a*c).hi<0
lo,hi=roots(mx)
l,r=roots(mn)
assert lo.hi<l.lo<l.hi<r.lo<r.hi<hi.lo
print('allowed r endpoints in order',*[x.show(14) for x in [lo,l,r,hi]])
for x in [lo,l,r,hi]: assert x.hi-x.lo<Q('1e-10')
for x in [0,Q('0.08'),Q('0.68'),Q('0.69'),Q('36')]:
    y=eta(T,P,x)
    print('r',x,'eta TP',y.show(25),allowed(y))
for name,j,k in [('zero source',E,None),('zero contrast',T,P)]:
    x=-j[-1]/(1-sum(j[:3])) if k is None else (j[-1]-k[-1])/(sum(j[:3])-sum(k[:3]))
    assert allowed(eta(T,P,x))
    print(name,x.show(),*[eta(i,t,x).show(25) for i,t in pairs])
    if k is not None: assert x.lo>Q('.08')
print('r=36 smaller d_e',eta(T,P,36,Q('1e-8')).show(25))
assert allowed(eta(T,P,36,Q('1e-8')))
# Shift all mass responses equally holding electromagnetic response fixed.
for shift in [0,1]:
    s=E[-1]+shift
    e=d*d*s*(T[-1]-P[-1])/(1+d*d*s*(T[-1]+P[-1])/2)
    print('universal shift',shift,e.show(25))
    assert (excluded if shift else allowed)(e)
def check(name,result,*constraints):
    s=z.SolverFor('QF_NRA')
    s.add(*constraints)
    out=s.check()
    print(name,out)
    assert result==out
x,t,k,u,v,n,m,eta0,D=z.Reals('x t k u v n m eta0 D')
M=k+x*(x+t)
a,b=k+(x+t)**2,k+x*x
check('two sources determinant',z.unsat,a*b-M*M!=k*t*t)
check('two sources second difference',z.unsat,a+b-2*M!=t*t)
check('two sources cleared identity',z.unsat,k*(a+b-2*M)**2!=t*t*(a*b-M*M))
check('exact normalized transfer',z.unsat,k==v*v,D==n*(u+m)/2,eta0*(1+D)==n*(u-m),
      eta0*(k+(n*v)*(u*v+m*v)/2)!=(n*v)*(u*v-m*v))
check('universal mass shift invisible',z.unsat,(u+x)-(m+x)!=u-m)
check('clock transfer ambiguous splitting',z.sat,u!=0,10000*m+17*u==0,11*m!=68*u)
# Rational outer grid around roots certified by interval arithmetic. Necessity
# follows from both quadratic signs. Enforce outer bounds on coefficients too.
def rval(x):return z.RealVal(str(x))
def outer(u,prefix):
    vars=z.Reals(' '.join(prefix+s for s in 'abc'))
    guards=[z.And(var>=rval(co.lo),var<=rval(co.hi)) for var,co in zip(vars,coeff(u))]
    return vars[0]*x*x+vars[1]*x+vars[2],[*guards]
def bounds(y):
    return rval(Q(y.lo*10**10//1,10**10)),rval(-Q((-y.hi)*10**10//1,10**10))
def within(inner):
    return z.Or(z.And(x>=bounds(lo)[inner],x<=bounds(l)[1-inner]),
                z.And(x>=bounds(r)[inner],x<=bounds(hi)[1-inner]))
p1,c1=outer(mn,'lower')
p2,c2=outer(mx,'upper')
check('outer containment',z.unsat,*c1,*c2,p1>=0,p2<=0,z.Not(within(0)))
check('inner sufficiency',z.unsat,*c1,*c2,within(1),z.Or(p1<0,p2>0))
print('exploratory after protocol')
for i,j,limit in [(Be,Ti,Q('3.9e-13')),(Be,Al,Q('3.3e-13'))]:
    # Correlate r algebraically before forming the interval
    def enclose(y):
        src=B(E,y)
        delta=(sum(j[:3])-sum(i[:3]))*y+i[-1]-j[-1]
        return d*d*src*delta/(1+d*d*src*(B(i,y)+B(j,y))/2)
    low,high=enclose(Box(lo.lo,l.hi)),enclose(Box(r.lo,hi.hi))
    print('Be test',limit,low.show(25),high.show(25))
    assert -limit<low.lo<low.hi<limit<high.lo
for i,j in pairs:
    delta=i[-1]-j[-1]
    print('mass drift/yr', (A*delta).show(32),'two-source difference',(d*d*delta*delta).show(25))
