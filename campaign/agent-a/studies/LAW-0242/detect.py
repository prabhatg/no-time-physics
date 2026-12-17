from math import pi,sqrt,exp,log,atan,erf,expm1,cos,sin
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
def out(name,*v):print(name,*('%.11g'%x for x in v))
M,m,v=2.435e27,.02,.001
hc,hbar=1.973269804593025e-7,6.582119569e-16
V=299792458.
kg=V*V/1.602176634e-19
yr=31557600/hbar
c=5000/V
B=c*c*kg
w=m*v*v/2
rho=.4e9*(100*hc)**3
n=rho/m
eps=sqrt(rho/(3*M*M*m*m))
lam=2*pi/(m*v)
tc=pi/w
N=n*lam**3
ceil=pi*B*n*yr/(12*M*M*w)
frac=8/pi**2
S=eps**2*tc**2*m*B/8
assert abs(S/(tc/yr)/ceil-1/2)<1e-12
out('density eps lambda_m time_s occupation spread',rho,eps,lam*hc,tc*hbar,N,sqrt(N))
out('B_occ/eps vs reciprocal square vs occ/eps^2',N/eps,eps**-2,N/eps**2)
out('kg B rod_full_length_m wavelength_m',kg,B,pi*c/m*hc,hc/m)
out('flat ceiling per kgyr, first mode, mean cold',ceil,ceil*frac,ceil*9.7125e-12/rho)
# kinetic E/w=u ~ chi-square(3), maximum at u=1
pdf=lambda u:sqrt(u/(2*pi))*exp(-u/2)
assert abs(quad(pdf,0,np.inf)[0]-1)<1e-9
out('Maxwell peak, ceiling kgyr, first mode, kgyr/count',pdf(1),ceil*pdf(1),ceil*pdf(1)*frac,1/(ceil*pdf(1)*frac))
out('block S I ideal, I for equal ref, I rod, Helstrom excess',S,4*S,2*S,4*S*frac,sqrt(-expm1(-4*S))/2)
out('phase 1 required kg, packing kg/m3, collection mass at 3000',1/(4*S),1/(4*S*(lam*hc)**3),3000*(lam*hc)**3)
out('alpha count, rod count, phase, hot occupancy 4K 300K',1/(3*ceil),1/(3*frac*ceil),1/(12*S),*[1/expm1(m/(8.617333262e-5*t)) for t in (4,300)])
# Mechanical chain, free or fixed at center, arbitrary masses and local springs
for Np in [3,11,31,100]:
    i=np.arange(Np,dtype=float)
    mass=1+.4*np.cos(i)
    X=np.cumsum(1+.2*np.sin(3*i))
    X-=X@mass/mass.sum()
    D=np.diff(np.eye(Np),axis=0)
    K=D.T@np.diag(2+.3*np.sin(i[1:]))@D
    e,U=eigh(K,np.diag(mass))
    assert abs(e[0])<1e-12 and e[1]>0
    u=U[:,1:]
    o=e[1:]
    weights=(u.T@K@X)**2/o
    inertia=mass@X**2
    b=X@K@X
    assert abs(weights.sum()/b-1)<1.e-8 and abs((weights/o).sum()/inertia-1)<1.e-8
    assert np.linalg.norm(u.T@mass)<1.e-10
    out('chain N sum/B inverse/I first fraction',Np,sum(weights)/b,(weights/o).sum()/inertia,weights[0]/b)
# Uniform rod, direct spatial integration
for j in [1,3,5,7]:
    a=quad(lambda x:sqrt(2)*x*sin(pi*j*x),-.5,.5)[0]
    b=(j*pi*a)**2
    assert abs(b-8/(pi*j)**2)<1.e-12
    out('rod j Bfrac Ifrac',j,b,12*a*a)
odds=np.arange(1,100000,2)
out('partial rod stiffness inertia sums',sum(8/(pi*odds)**2),sum(96/(pi*odds)**4))
# Lorentzian integration, flat band width W centered on resonance, a = Γs/W, t=Γb/W
def captured(a,t):
    return t/(a+t)*(2/pi)*atan(1/(a+t))
for a in [1e-2,1e-6,1e-12]:
    opt=minimize_scalar(lambda y:-captured(a,exp(y)),bounds=(log(a),3),method='bounded',options={'xatol':1e-12})
    for t in [a,exp(opt.x),1.]:
        r=captured(a,t)
        width=a+t
        # detuning variable x=(Γs+Γb) sinh(u)/2
        f=lambda u: t/width/pi/np.cosh(u)
        lim=np.arcsinh(1/width)
        num=quad(f,-lim,lim,epsabs=1e-12)[0]
        assert abs(num/r-1)<1e-6
        out('port a t peak area_fraction',a,t,4*a*t/width**2,r)
# Unit-flux two port: solve for outgoing amplitudes for both directions
for x in [-1.,0.,.1,10]:
    gs,gb=.1,.9
    u=np.sqrt([gs,gb])
    mat=np.eye(2)-np.outer(u,u)/(.5*(gs+gb)-1j*x)
    assert np.linalg.norm(mat.conj().T@mat-np.eye(2))<1e-14 and abs(mat[0,1]-mat[1,0])<1e-14
    p=abs(mat[1,0])**2
    out('single input x recorded unobserved reflected',x,.9*p,.1*p,1-p)
# phase FI from two Poisson ports at quadrature, both inputs non-vacuum
for ratio in [.01,1,1e4]:
    L=ratio*S
    means=np.array([(S+L)/2]*2)
    deriv=np.array([1,-1])*sqrt(L*S)
    F=sum(deriv**2/means)
    assert abs(F/(4*S)-ratio/(1+ratio))<1e-12
    out('LO ratio joint FI common',ratio,F,0)
