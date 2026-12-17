"""Low-z shape filters for three distinct horizon prescriptions."""
import numpy as np
from math import pi
from scipy.optimize import minimize,minimize_scalar,brentq
from scipy.integrate import quad
z,M,sM,R,sR,rho=np.loadtxt('desi.txt',usecols=(1,2,3,4,5,6)).T
r=.00009
H=67.4
lo=3/(2*pi)
hi=lo/2
x,w=np.polynomial.legendre.leggauss(40)
t=1+(1+x[:,None])*z/2
def efs(A,B,m=.3):
    n=2*(1-A)/(1-B)
    return n,m/(1+2*A-3*B),r/(1+A-2*B)
def coupled(A,B):
    return 3*(1-A)/(1-1.5*B),0.,r/(1+3*A-6*B)
def hist(shape,u):
    n,b,k=shape
    return b*u**3+k*u**4+(1-b-k)*u**n
def slope(shape,u):
    n,b,k=shape
    return 3*b*u**3+4*k*u**4+n*(1-b-k)*u**n
def score(shape,profile=False,report=False):
    E=lambda u:np.sqrt(hist(shape,u))
    F=E(1+z)*z/2*(w@(1/E(t)))
    ap=sum((M-R*F)**2/(sM**2+F**2*sR**2-2*F*rho*sM*sR))
    h=71.33/E(1.12) if profile else H
    H12=h*E(1.12)
    total=ap+((H12-71.33)/4.2)**2
    if not report:return total
    F2=[E(1+u)*quad(lambda t:1/E(t),1,1+u,epsabs=1e-12)[0] for u in z]
    assert max(abs(F-F2))<1e-10
    q=lambda z:slope(shape,1+z)/2/hist(shape,1+z)-1
    transition=brentq(q,0,z[-1]) if q(0)*q(z[-1])<0 else -1
    return h,q(0),transition,ap,H12,total
def report(label,shape,A=0.,B=0.,m=.3,profile=False,exchange=False):
    u=np.linspace(1,3.33,1001)
    y=hist(shape,u)
    d=slope(shape,u)
    radiation=r*u**4
    if exchange:
        matter=(d-4*radiation)/3
        assert max(abs(y-matter-radiation-A*y+B*d/2))<1e-11
        m=matter[0]
        n,b,k=shape
        assert b==0 and k<=r
        # m/u^4 decreases (or is constant) for n<=4, hence endpoint test.
        assert n<=4 and (matter[-1]>0)==(label!='exchange16')
    elif label.startswith('EFS'):
        matter=m*u**3
        assert max(abs(2*(1-A)*y-(1-B)*d+matter+2*radiation))<1e-11
        # Independent check via a GR background fluid with rho_X=y-matter-radiation.
        X=y-matter-radiation
        P=(d-3*matter-4*radiation)/3-X
        assert max(abs(y-d/2+(matter+2*radiation+X+3*P)/2))<1e-11
    print(label,*('%.9g'%v for v in (A,B,m,*shape,*score(shape,profile,True))))
print('model A B dust_today n b k H0 q0 ztrans AP H12 total')
report('Lambda',(0,.3,r))
report('noLambda',(0,1-r,r),m=1-r)
for tag,A,B in [('16',1.,0.),('17',lo,hi)]:
    report('EFS'+tag,efs(A,B),A,B)
    report('exchange'+tag,coupled(A,B),A,B,exchange=True)
for free,profile in [(False,False),(True,False),(True,True)]:
    fits=[]
    bounds=[(lo,1),(0,hi)]+([(.1,.6)] if free else [])
    for A,B in [(lo,hi),(lo,0.),(1.,0.),(1.,hi),(.75,.1)]:
        for m in ([.15,.45,.6] if free else [.3]):
            res=minimize(lambda v:score(efs(*v),profile),[A,B]+([m] if free else []),
                         method='L-BFGS-B',bounds=bounds,tol=1e-11)
            if res.success:fits.append(res)
    fit=min(fits,key=lambda a:a.fun)
    assert sum(f.fun<fit.fun+1e-5 for f in fits)>=2
    report('EFS18'+('free' if free else 'fixed')+('H' if profile else ''),efs(*fit.x),*fit.x,profile=profile)
    if free:
        m=fit.x[-1]
        def X(u):return hist(efs(*fit.x),u)-m*u**3-r*u**4
        print("zero_z and X(zmax)",*(("%.8g"%x) for x in [brentq(X,1.,3.33)-1,X(3.33)]))
for profile in (False,True):
    fit=minimize_scalar(lambda n:score((n,0.,0.),profile),bounds=(0.,3.),method='bounded',options={'xatol':1e-10})
    assert fit.success
    report('dustPower'+('H' if profile else ''),(fit.x,0.,0.),1-fit.x/3,0.,fit.x/3,profile=profile)
def maximum(A,B):
    n,b,k=efs(A,B,1.)
    u=1+z[-1]
    return min(.6,((1-k)*u**n+(k-r)*u**4)/(u**3-b*(u**3-u**n)))
def param(v):
    A,B,f=v
    return A,B,f*maximum(A,B)
for profile in [False,True]:
    fits=[]
    for A in [lo,.75,1.]:
        for B in [0.,.12,hi]:
            for f in [.5,1.]:
                res=minimize(lambda v:score(efs(*param(v)),profile),[A,B,f],
                             method='L-BFGS-B',bounds=[(lo,1),(0,hi),(0,1.)],tol=1e-11)
                if res.success:fits.append(res)
    good=[f for f in fits if param(f.x)[2]>=.1]
    fit=min(good,key=lambda a:a.fun)
    assert sum(f.fun<fit.fun+1e-5 for f in good)>=2
    A,B,m=param(fit.x)
    assert m>=.1 and m<=maximum(A,B)
    report('EFSpositive'+('H' if profile else ''),efs(A,B,m),A,B,m,profile=profile)
shape=(1,0.,r/3)
u=np.linspace(1,3.33,1001)
y=hist(shape,u)
assert min(y-r*u**4)>0
assert max(abs(slope(shape,u)-y-r*u**4))<1e-12
report('bulkPressure',shape,1.,0.,1-r)
