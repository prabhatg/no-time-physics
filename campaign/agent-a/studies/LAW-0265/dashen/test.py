"""Dashen test in the anomalous-singlet decoupling limit. TeV in the spectrum tests, GeV otherwise."""
from fractions import Fraction as R
import z3 as z
from flint import arb as A,ctx
import gauge as gu, interval as iv

def check(name,expect,*pred):
    s=z.Solver()
    s.add(*pred)
    result=s.check()
    assert result==expect
    print(name,result)
    if result==z.sat:print("witness inverse TeV",*[s.model().eval(a) for a in v])

v=z.Reals("v0 v1 v2 v3 v4 v5 v6")
box=[v[0]<=z.Q(1,30),v[-1]>=z.Q(1,4000)]+[a>=b for a,b in zip(v,v[1:])]
cp=v[0]>=sum(v[1:])
check("equal_lightest_preserves",z.unsat,*box,cp,v[0]==v[1])
check("spread_lt_six_preserves",z.unsat,*box,cp,v[0]<6*v[-1])
check("large_spread_breaks",z.sat,*box,z.Not(cp),v[0]>6*v[-1],v[0]>v[1])
for name,masses,sgn in [
        ("benchmark",[45]*5+[300]*2,1),
        ("lopsided",[30]+[150]*4+[1800]*2,-1),
        ("critical",[36]+[150]*4+[1800]*2,0),
        ("broken",[45]+[150]*4+[1800]*2,1)]:
    r=[R(1,a) for a in masses]
    dr=sum(r[1:])-r[0]
    print(name,'TeV^-1 margin',dr)
    assert (dr>0)-(dr<0)==sgn
    check(name,z.sat,*box,*(a==z.Q(1,b) for a,b in zip(v,masses)),sum(v[1:])-v[0]==z.Q(dr.numerator,dr.denominator))
# Certify first gauge meeting, respecting the continuous threshold scheme of LAW-0264.
prev=iv.rhs
def rhs(tag,x):
    val=prev(tag,x)
    if isinstance(val[0],A):assert val[0]<val[1]
    return val
iv.rhs=rhs
def show(key,*args):print(key,*[A(a).str(10) for a in args])
pi=A.pi()
for d in (30000,36000,45000):
    q,u,l=150000,1800000,1100
    x=gu.run("DUUQQL",[d,u,u,q,q,l])
    bounds=['%.12g'%(x[0]*k) for k in (.99995,1.00005)]
    d,q,u,l=map(A,(d,q,u,l))
    gap=iv.calc("DUUQQL",[d,u,u,q,q,l],bounds)
    cost=(3*d**4+12*q**4+6*u**4+2*l**4)/(32*pi*pi*iv.G**4)
    show("D quartic",d,cost)
    assert abs(gap)<A('.25') and cost<A('.1') and A(bounds[0])>A(10)**A('15.5')
# Static aligned cone, solve for light phase by bracket on an increasing function.
ctx.prec=240
pi=A.pi()
m=A(45000); M=A(300000); T=5*m+2*M
def root(frac):
    theta=pi*frac
    lo=A(0);hi=pi/5
    def phi(t):return (m*t.sin()/M).asin()
    def fun(t):return 5*t+2*phi(t)-theta
    assert fun(lo)<0 and fun(hi)>0
    for _ in range(130):
        x=(lo+hi)/2
        if fun(x)<0:lo=x
        else:
            assert fun(x)>0
            hi=x
    a=lo.union(hi)
    b=phi(a)
    g=(5*m*a.cos()+2*M*b.cos())/T
    j=m*a.sin()/T
    show("angle/pi a b g j Fx Fy",frac,a,b,g,j,g*theta.cos()+j*theta.sin(),g*theta.sin()-j*theta.cos())
    return a,b,g,j
for i in (1,2,3,4):a,b,g,j=root(A(i)/4)
bar=g-1+2*m/T
norm=((pi-a)**2+4*a*a+2*b*b)/2
show("barrier fraction, kinetic/F², slope jump fraction",bar,norm,2*j)
assert bar>0
F=A('1.04791e-5');r=A('.002030978105');P=A('2.435e18');G=A('1555848.307')
H=G**2/(A(3).sqrt()*P)
S=3*H**2*r
for L in [F**3*T/iv.f,S]:
    height=L*r*bar
    K=norm*F*F
    width=(2*K/height).sqrt()
    tau=2*(2*K*height).sqrt()
    frac=tau*H/(3*P**2*H**2)
    show("slope barrier widthH tensionUpper sheetFraction",L,height,width*H,tau,frac)
    show("scaleStress 1/(width*4piF) m_U/(4piF) slopeAtY",1/(4*pi*F*width),M*r/(iv.f*4*pi*F),L*j)
