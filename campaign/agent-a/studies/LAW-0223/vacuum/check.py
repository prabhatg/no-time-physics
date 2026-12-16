from flint import arb as A,arb_poly as P,ctx
import z3 as z
ctx.prec=190
def show(*xs): print(*(s.str(13) if isinstance(s,A) else s for s in xs))
def cert(name,e):
    s=z.SolverFor('QF_NRA');s.add(e)
    assert s.check()==z.unsat
    print(name,'unsat')
x,y,h,l,v=z.Reals('x y h l v')
cert('dimensionless closure',z.And(h>0,v>0,x>0,x*x*h**4==v,y==3*l*h*h*x,y*y!=9*l*l*v))
cert('past radius increases',z.And(0<=x,x<y,y<1,0<=v,v<1,1-y+y*v>=1-x+x*v))
cert('third moment obstruction',z.And(x>=2*y,y>=0,8*(x-y)**3<x**3))
cert('disjoint tail rivals',z.And(l>=z.Q(7,10),l<=z.Q(75,100),z.Or(l<=z.Q(1,2),l>=1)))
u=P([0,1]);pi=A.pi()
def volume(ol,m=32,n=18):
    def I(f):
        F=f.integral()
        return F(1)-F(-1)
    b=A(1)/(2*m)
    tip=A(0); val=A(0); age=A(0); err=A(0)
    for i in reversed(range(m)):
        c=(2*i+1)*b
        x=c+b*u
        d=1-ol+ol*c**6
        r=ol*(x**6-c**6)*(1/d)
        bound=ol*((c+b)**6-c**6)/d
        assert bound<1
        # coefficients of (1+r)^(-1/2)
        p=P([1]);a=A(1);term=P([1])
        for k in range(1,n+1):
            a*=-A(2*k-1)/(2*k)
            term*=r
            p+=a*term
        factor=2/d.sqrt()
        err=err.max(factor*bound**(n+1)/(1-bound))
        g=factor*p
        G=g.integral()
        C=tip+b*(G(1)-G)
        val+=b*I(x**7*C**4)
        age+=b*I(x*x*g)
        tip=C(-1)
    B=2/(1-ol).sqrt()+err
    vol=8*pi/3*(val+A(0,(B**3*err/2).upper()))
    age+=A(0,err.upper())
    return vol,age,err
L=A('.685')
vol,age,err=volume(L)
alt,altage,err2=volume(L,64,16)
assert vol.overlaps(alt) and age.overlaps(altage)
show('volume,age,max kernel remainder',vol,age,err)
show('refinement',alt,altage,err2)
assert abs(vol-A('.12308'))<A('1e-5') and vol.rad()<A('1e-10')
H=A('1.1776e-61')
target=A('2.85e-122')
show('inferred from supplied background Lambda, ratio',3*L*H**2,3*L*vol.sqrt())
def upper(t):return (t/A(2).sqrt()).erfc()/2
for label,V,F in [('Hubble',A(1),A(1)),('past',vol,A(1)),('transported',vol,A(1,'0.00005605'))]:
    N=V/H**4
    sigma=(F/N).sqrt()
    y=target/sigma
    q=upper(y)
    near=upper(y*A('.9'))-upper(y*A('1.1'))
    show(label,'mean,rms,ratio',N,sigma,y)
    show('normal positive, upper, two-sided, signed ten percent',A('.5'),q,2*q,near)
    if label!='Hubble':
        assert abs(y-A('.721'))<A('.002') and 2*q>A('.05')
    else:assert 2*q<A('.05')
# direct Poisson ratio bound
s=H**2/vol.sqrt()
eps=1000000*s
tail=2*(-A(49)**2/3).exp()
assert 4*eps+100*s+10*tail<A('1e-110')
show('grid h, log error, outside mass',s,eps,tail)
lo=A('.685');hi=A('.99')
for i in range(12):
    mid=(lo+hi)/2
    p=3*mid*volume(mid)[0].sqrt()
    if p>1:hi=mid
    else:
        assert p<1
        lo=mid
assert 3*lo*volume(lo)[0].sqrt()<1 and 3*hi*volume(hi)[0].sqrt()>1 and hi-lo<A('.001')
show('unit rms closure between',lo,hi)
# Explicit count witnesses with identical first two moments and an infinite third
# v=Var(U), p=P(I=1) with ell=ceil(sqrt(N))
v=(2+(A(2).zeta()+A(3).zeta())/8)/2
p=A(1,'1e-110')/v
assert p>0 and p<1
for zprob in [A(1)/3,A(2)/3]:
    plus=p*(A(4).zeta()/8+zprob)/2
    show('heavy variance, activation, upper tail',v,p,plus)
