"""Analytic proper-time moments. Integrals with verified right-half-plane branches."""
from flint import acb as C,arb as A,ctx
import numpy as np
from scipy.special import expn
from scipy.integrate import quad
from scipy.optimize import brentq
ctx.prec=120
D=64
pi2=A.pi()**2
def I(j,m):return D**(j-1)*(m/D).expint(j)
def avg(j,m,x,p=0):
    def f(u,analytic):
        a=m+x*u*(1-u)
        if not a.real>0:return C('nan')
        return I(j,a)*(1-2*u)**p
    y=C.integral(f,0,1,rel_tol=1e-23,abs_tol=1e-23).real
    assert y.is_finite() and y.rad()<1e-15
    return y
def k2bar(m,x):
    return (I(3,m)-avg(3,m,x))/x
def fI(j,m):return D**(j-1)*expn(j,m/D)
def mean(j,m,x):return quad(lambda w:fI(j,m+x*w*(1-w)),0,1,epsrel=1e-13)[0]
def vals(m,x,xi):
    I2=fI(2,m)
    b=xi-.25
    # Hessian in units 1/(16π²) divided by x I2
    h2=((fI(3,m)-mean(3,m,x))/(x*I2)-xi)/2
    z=1.25*(mean(3,m,x)-fI(3,m))-3*b*x*mean(2,m,x)+3*b*b*x*x*mean(1,m,x)
    h0=-(1/6-xi)-(z/(x*I2)-(-5/24-3*b))
    return h2,h0
def crossing(m,xi,j):
    def fun(x):return vals(m,x,xi)[j]
    return brentq(fun,.001,1e6)
for mass in [1,4]:
    m=A(mass)
    i2=I(2,m);i3=I(3,m);i1=I(1,m);B0=i1/(48*pi2)
    crit=k2bar(m,A(D))/i2
    print('M',mass,'critical xi at cutoff',crit.str(19),'B0',B0.str(14),'vacuum',(-i3/(16*pi2)).str(14))
    print('Einstein c at xi=0', (i2/(192*pi2)).str(14))
    assert 0<crit<A(1)/6
    for xi in [1/12,.15]:
        print('xi',xi,'tensor and trace zeros in x (numeric)',*[crossing(mass,xi,j) for j in (0,1)])
    for x0 in [.25,1,4,16,64]:
        x=A(x0)
        K=k2bar(m,x)
        B=avg(1,m,x,2)/(16*pi2)
        step=A('1e-6')
        deriv=(k2bar(m+step,x)-k2bar(m-step,x))/(2*step)
        J2=avg(2,m,x);J1=avg(1,m,x)
        # Cosine of integration variable has been eliminated in favor of the parameter u.
        assert (B-(i2-J2)/(8*pi2*x)).contains(0)
        for xi in [A(0),A(1)/12,A(3)/20,A(1)/6,A(1)/5]:
            b=xi-A(1)/4
            c=(A(1)/6-xi)*i2/(32*pi2)
            y2=(K-xi*i2)/(32*pi2)
            R=-A(5)*K/4-3*b*J2+3*b*b*x*J1-(-A(5)/24-3*b)*i2
            y0=-2*c-R/(16*pi2)
            fd=-4*(deriv-xi*(I(2,m+step)-I(2,m-step))/(2*step))/(32*pi2)
            err=abs(fd-B+6*xi*B0)
            assert err<1e-9
            shifted=-4*(deriv-xi*(I(2,m+step)-I(2,m-step))/(2*step)+A(".002")*32*pi2)/(32*pi2)
            assert abs(shifted-B+6*xi*B0)>A(".00799")
            assert abs(shifted-fd+A(".008"))<1e-10
            for z,num in zip([y2,y0],vals(mass,x0,float(xi))):
                assert abs(z-num*i2/(16*pi2))<1e-9
            if xi==0:assert y2>0 and y0<0
            if xi>=A('.19'):assert y2<0
            print('x xi K2/x K0/x B absFDerror',x0,xi.str(7),y2.str(10),y0.str(10),B.str(10),err.str(4))
    # Independent direct floating integral of slope at zero.
    print('IR shapes ξ=0 at .001',*vals(mass,.001,0))
    assert max(abs(np.array(vals(mass,.001,0))-[1/12,-1/6]))<.0001
    print('mass contact M*x*.002 shifts test by',-.008)
