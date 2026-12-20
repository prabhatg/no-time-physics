"""Leading induced visibility loss for a conserved quadrupole contrast."""
from math import pi,sqrt,exp,log,log10,e
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
import numpy as np

eta=np.diag([1.,-1.,-1.,-1.])
D=np.diag([1.,-1.,0.])
def check(x):
    # Angular check at omega = 1, Gaussian factors removed.
    total=np.zeros(2)
    for z,w in zip(*leggauss(5)):
        for h in range(12):
            a=2*pi*h/12
            k=x*np.array([sqrt(1-z*z)*np.cos(a),sqrt(1-z*z)*np.sin(a),z])
            q=np.r_[1.,k]
            T=np.zeros((4,4))
            T[1:,1:]=D
            T[1:,0]=T[0,1:]=D@k
            T[0,0]=k@D@k
            T*=-.5
            assert np.linalg.norm(T@eta@q)<1e-14
            # Direct trace reversal and both timelike projectors
            R=T-.5*eta*np.sum(T*eta)
            P=np.outer(eta@q,eta@q)/(1-x*x)-eta
            p0=np.sum(R*P)**2/3
            p2=np.trace(R@P@R@P)-p0
            total+=np.array([p2,p0])*w/24
    target=.5*np.array([1-2*x*x/3+4*x**4/45,x**4/90])
    assert np.max(abs(total-target))<1e-10
for v in (0,.2,.5,.8,.99):
    check(v)
print('5 momentum ratios passed conservation and angular test')
def I(a):
    return quad(lambda x:x*x*(1-2*x*x/3+4*x**4/45)/(1+(a*x)**2)**4,0,1)[0]
assert abs(I(0)-67/315)<1e-14
print('R/(c tau) attenuation')
for a in [0,.1,1,10]:
    print(a,'%.9g'%(I(a)/I(0)))
G=6.67430e-11
c=299792458
M,d,R=1e-14,1e-6,1e-5
print('maximum fractional rest density contrast per branch %.8g'%(16/(3*e)*(d/R)**2))
print('tau_s masslessDirac complexConformal equalTwistIR')
for tau in (.01,.1,1):
    loss=24*I(R/(c*tau))/(80*pi)*(G*M*d*d/(c**5*tau**3))**2
    print(tau,*('%.9g'%q for q in (loss,loss/3,5*loss/3)))
y=(2*.006376*.1/6.582119569e-16)**2
print('n3 massive squared threshold %.8g log10 bound relative to zero mode %.8g'%(
    y,log10(28*(1+y+y*y/2+y**3/6))-y/log(10)))
