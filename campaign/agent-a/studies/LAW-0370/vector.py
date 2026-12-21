"""Coefficient of curl(A)^2 in the stationary layer action for a specified pair cutoff."""
from flint import arb,acb,ctx
ctx.prec=200
pi=arb.pi()
def layer(z):
    return (-z).exp()*(1-9*z+8*z*z-4*z**3/3)
def vector(n,j):
    rho=arb(n)
    def f(h,analytic):
        if analytic and not (h.real>-1 and h.real<1):
            return acb('nan')
        y=1-h*h
        H=(11*h-h**3-9*y*y*((1+h).log()-(1-h).log())/2)/2
        H-=j*h*(3+20*h*h-11*h**4)/3
        return h*layer(pi*rho*y*y/24)*H/288
    delta=arb(2)**(-125)
    # Split once just outside the boundary layer at large density.
    cut=max(arb(0),1-12/rho.sqrt())
    edges=([arb(0),cut] if cut>0 else [arb(0)])+[1-delta]
    integral=sum(acb.integral(f,a,b,abs_tol=1e-36,rel_tol=1e-36,deg_limit=152)
                 for a,b in zip(edges,edges[1:]))
    assert integral.imag.contains(0)
    val= -16*pi*rho*rho.sqrt()/arb(6).sqrt()*(integral.real+arb(0,delta))
    assert val.rad()<arb('1e-16')
    return val

def direct(n,j):
    from numpy import pi,sqrt,exp
    from numpy.polynomial.legendre import leggauss
    x,w=leggauss(32)
    v=(1+x)/2
    T=v[:,None]
    z=pi*n*T**4*(1-v*v)**2/24
    dW=exp(-z)*(-10+25*z-12*z*z+4*z**3/3)
    q=pi*(1-v*v)*(1+8*v*v-v**4)/1728
    avg=((w/2)*v**2*dW*n*T**4*q).sum(axis=1)
    return -16*pi*n**1.5/sqrt(6)*sum(w/2*v**5*(1-j*v)*(1/36+avg))

if __name__=='__main__':
    print('rho hard tapered sqrt(rho)*(hard-.25) sqrt(rho)*(tapered-.25), ±2e-11')
    for n in [1,16,256,4096,65536,262144,2**24,2**32,2**36]:
        a,b=[vector(n,j) for j in [0,1]]
        scaled=[(x-arb(1)/4)*arb(n).sqrt() for x in (a,b)]
        assert all(k.rad()<arb("1e-11") for k in scaled)
        print(n,*('%.12f'%float(v) for v in (a,b,*scaled)))
        for j,v in enumerate([a,b]):
            if n<=16:
                assert abs(float(v)-direct(n,j))<1e-8
            if n==65536:
                assert abs(4*v-1)<arb('.02')
            if n==2**36:
                assert abs(scaled[j]-(1-2*j)*arb(6).sqrt()/pi)<arb(".0001")
            if n==2**32:
                assert abs(scaled[j]-(1-2*j)*arb(6).sqrt()/pi)<arb('.001')
    print('Moving boundary cross-checks passed. Zero layers remove both the W(0) reach and W derivative terms.')

def shift(n,j):
    rho=arb(n)
    b=pi*rho/24
    if j==0:
        return 2*pi*rho*rho.sqrt()*(-b).exp()/27/arb(6).sqrt()
    return pi/54/arb(6).sqrt()*(pi/24)**(-arb(7)/4)*b.gamma_lower(arb(7)/4)/rho.sqrt().sqrt()

def direct_shift(n,j):
    from numpy import pi,sqrt,exp
    from numpy.polynomial.legendre import leggauss
    x,w=leggauss(80)
    v,w=(1+x)/2,w/2
    T=v[:,None] if j else 1.
    z=pi*n*T**4*(1-v*v)**2/24
    integ=T**6*v**5*exp(-z)*(1-9*z+8*z*z-4*z**3/3)
    y=w@(integ@w) if j else integ@w
    return 16*pi*n**1.5/sqrt(6)/36*y

if __name__=='__main__':
    print('exploratory gate shifts, B² normalization, ±2e-11')
    print('rho hard-shift taper-shift taper-total')
    for n in [1,16,256,4096,65536,262144,2**24,2**32,2**36]:
        a,b=[shift(n,j) for j in (0,1)]
        total=vector(n,1)+b
        assert min(a,b)>0 and total.rad()<arb('1e-16')
        if n<=256:
            for j,c in enumerate([a,b]):
                assert abs(direct_shift(n,j)-float(c))<1e-9
        print(n,*('%.12f'%float(v) for v in (a,b,total)))
    print('asymptotic taper-shift coefficient %.12f'%float(pi/54/arb(6).sqrt()*(pi/24)**(-arb(7)/4)*(arb(7)/4).gamma()))
