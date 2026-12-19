from ring import *
from scipy.optimize import brentq
from scipy.integrate import quad
def force(a,c):return 6*a-c*2*pi/3*a/(1-a*a)**1.5
def stiffness(a,c):return 6-c*2*pi/3*(1+2*a*a)/(1-a*a)**2.5
ref=quad(lambda x:(.4*pi*np.sin(2*pi*x))**2/(2*pi),0,1)[0]
print('work integral',fmt(ref,ref/pi))
for row in np.loadtxt('corrected.dat'):
    n,A=row[:2]
    if not A:
        i=np.arange(n)
        d=.2*np.diff(np.cos(2*pi*np.arange(n+1)/n))
        K=1/np.sin(pi/n)
        assert abs(row[8]-K*np.sum(1-np.cos(d))/ref)<1e-9
        # < double commutator >/2 from the diagonal difference on each link
        print('flat n weak finite k',fmt(n,K*(d@d)/2/ref,row[8]))
def energy(a,n):
    f=vacuum(n,a)
    return f[5]+pi/6
for c in [1,2]:
    b=brentq(lambda a:stiffness(a,c),0,.9)
    print('species turning point max force',c,fmt(b,force(b,c)))
    for mu in [0,.1,.3]:
        if mu>force(b,c):print('no local minimum',mu);continue
        a=brentq(lambda a:force(a,c)+mu,-b,0)
        err=[]
        for n in [256,512]:
            h=.0002
            err.append(6*a+mu+c*(energy(a+h,n)-energy(a-h,n))/(2*h))
        print('mu A stiffness clock ratio residuals',fmt(mu,a,stiffness(a,c),(1+a)/(1-a),*err))
