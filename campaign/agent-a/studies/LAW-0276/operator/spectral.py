from flint import arb as R,acb as C,ctx
from math import factorial
ctx.prec=300
pi=R.pi();c=pi/24;b=4/R(6).sqrt()
N=180
def coeff(j):
    u=1+R(j)/2
    p=-(u-R('.5'))*(u-1)*(u-R('1.5'))*4/3
    dp=-4*(u-1)**2+R(1)/3
    a=b*pi/2*u.gamma()*c**-u/(4**j*factorial(j)*factorial(j+1))
    h=(u.digamma()-c.log())/4-(R(j+1).digamma()+R(j+2).digamma())/2
    return a*p/2,a*(p*h+dp/4)-(b if j==0 else 0)
cs=[coeff(j) for j in range(N)]
def F(z):
    z=C(z)
    l=z.log()-R(4).log()
    p=q=C(0)
    for a,g in reversed(cs):
        q=q*z+p+a/z
        p=p*z+a*l+g
    return p,q
# Radius .01 for cut divided by x^2, and 32 for full off-cut truncation.
def tail(a):
    # |coefficient| bound using Gamma(u)<=j!, c^-u <8*3^j
    # and P, P', digamma estimates in README. At j=N ratio <.15.
    return R(1000)*(R(3)/4)**N*a**(N-2)*N**4/factorial(N+1)
def report(tag,*args):
    print(tag,*(x.str(12) for x in args))
def root(m2):
    z=C(-25.5,3.75)
    for i in range(7):
        f,df=F(z)
        z=(z-(f-m2)/df).mid()
    r=R('1e-24');err=R(0,r);square=z+C(err,err)
    assert abs(square)<32 and abs(square)>1 and square.imag>0
    f,df=F(z);slope=df.mid()
    rem=abs(f-m2)+tail(R(32))*32**2+r*abs(F(square)[1]-slope)
    assert rem<r*abs(slope)
    print("centre",z.str(32))
    report('zero m2 centre disk-radius residual-ratio',m2,z,r,rem/(r*abs(slope)))
    report('k=0 mode L*growth and L*oscillation',square.sqrt().real,square.sqrt().imag)
def cut():
    # F(-x-i0)/x - 1, future timelike
    q=R('.01')
    err=sum(abs(a)*q**(j-2) for j,(a,_) in enumerate(cs[3:],3))+tail(q)
    assert -cs[2][0]-err>R('.38')
    report('leading z²log(z/4), z², max log-coefficient remainder',*cs[2],err)
    report('scaled tail bounds .01 and 32',tail(q),tail(R(32)))
    for M in [10000,100000]:
        for mass in ['5e-11','125','173']:
            x=(R(mass)/M)**2
            assert 0<x<q
            p=(x/4).log()
            assert abs(p)<90
            l=C(p,-pi)
            h=sum((a*l+g)*(-x)**(j-2) for j,(a,g) in enumerate(cs[2:],2))
            ball=R(0,tail(q))
            h+=C(ball,ball)
            delta=x*h
            lead=x*(cs[2][0]*l+cs[2][1])
            assert delta.imag>0 and abs(delta-lead)<R('.001')*abs(delta)
            report('scale mass relative inverse-propagator correction and LO fractional error',R(M),R(mass),delta,abs((delta-lead)/delta))
def direct():
    # Numerical independent Bessel quadrature at future-timelike and spacelike points
    from scipy.special import kv
    from scipy.integrate import quad
    from math import pi,exp
    from cmath import sqrt
    for z in [.008,-.008]:
        root=sqrt(z).conjugate()
        def integrand(s):
            y=pi/24*s**4
            return 4*pi/root*s*s*exp(-y)*(1-9*y+8*y*y-4*y**3/3)*kv(1,s*root)
        a=quad(lambda s:integrand(s).real,0,7,epsabs=2e-10,epsrel=2e-10)[0]
        d=quad(lambda s:integrand(s).imag,0,7,epsabs=2e-10,epsrel=2e-10)[0]
        n=float(b)*(complex(a,d)-1)
        exact=complex(F(C(z))[0]).conjugate()
        assert abs(n-exact)<1e-9
        print('Bessel check %.4f %.8g %.8g passed'%(z,n.real,n.imag))
if __name__=='__main__':
    cut();direct()
    for m2 in [R(0),R('.0173')**2]:root(m2)
