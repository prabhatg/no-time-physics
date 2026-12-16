"""One hypermultiplet, squared masses x=(1+delta)^2 and 1 in DR-bar."""
from flint import arb as A,ctx
ctx.prec=176
pi=A.pi()
def scale(x):return int((x*10**12).floor().unique_fmpz())
def L(x,mu):return (x/(mu*mu)).log()
def T(x,mu):return x*(L(x,mu)-1)/(16*pi*pi)
def vac(x,mu):return x*x*(L(x,mu)-A(3)/2)/(16*pi*pi)
def B(z,mu):
    v=2*A(mu).log()
    if z>0:
        t=(1+4/z).sqrt()
        v+=2-2*t*(1/t).atanh()
    elif z<0:
        t=(-4/z-1).sqrt()
        v+=2-2*t*(1/t).atan()
    return v/(16*pi*pi)
for mu in (8,16,64,256):
    for i in [-4,-1,0,1,4]:
        m=1+A(i)/32; x=m*m
        rho=vac(x,mu)-vac(A(1),mu)
        u=T(x,mu);v=T(A(1),mu)
        invG=(u/3+v/6)/pi
        conf=v/(6*pi)
        z=-(2*L(x,mu)+4*L(A(1),mu))/(48*pi*pi)
        difference=4*x.log()/(48*pi*pi)
        tad=4*(u-v)
        hI=tad
        hR=tad+8*x.log()/(16*pi*pi)
        assert invG<conf<0 and z>0
        if i!=0:
            assert i*rho<0 and i*tad<0 and i*hR<0 and i*difference>0
        else:
            for y in (rho,difference,tad,hR):assert y.contains(0)
            assert z.overlaps(2*B(A(0),mu))
            rho=difference=tad=hR=A(0)
        print('split',mu,i,0,*map(scale,[rho,z,difference,invG,conf,tad,hR]))
    for d in (8,4):
        k=d-2*B(A(0),mu)
        assert k>0
        for q in [A(1)/16,A(1)/4,A(1),A(4)]:
            eff=k+2*B(q,mu)
            assert eff>0 and eff<d
            print('spacelike',mu,d,scale(q),scale(eff),scale(1/(2*q*eff)))
        for val in [150,199]:
            s=(A(val)/100)**2
            b=B(-s,mu);b0=B(A(0),mu)
            scalar=-s*(k+2*b)
            assert scalar<0 and b>b0>0 and -k/2<0
            print('timelike',mu,d,val,*map(scale,[k,b,b-b0,-k/2,scalar]))
# Independent recovery of the old PV mass counterterm shifts.
def prior(s):
    A0=A(0)
    for i,w in enumerate((1,-3,3,-1)):
        x=A(1+i*256**2)
        r=(4*x/s-1).sqrt()
        A0+=w*(2-2*r*(1/r).atan()-x.log())
    return A0/(16*pi*pi)
for val in [150,199]:
    s=(A(val)/100)**2
    old=prior(s)
    now=B(-s,256)
    print('contacts',val,scale(old),scale(now))
    assert now>old>0
