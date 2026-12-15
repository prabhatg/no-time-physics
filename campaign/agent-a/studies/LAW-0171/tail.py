import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from model import A,C,K,P,M,ar,hb,H0,mass,fr,spec,show,fe
edge=mass*ar/(4*P*hb)
q=mass**2/(8*P**2*M**2)
def shd(f):
    assert f>10*fr and f<edge
    return 24*K*q*(f/(2*edge))*(1-f/edge)**2/f**3
show('q,edge,energy_eV,fraction,Omega',q,edge,2*P*hb*edge*10**9,q/6,q/6*(4*P)**2*K/H0**2)
for n in [10000,20000,675000,10**6,1350000,2000000,15000000,15600000,17845000,35690000]:
    f=A(n)
    sh=shd(f)
    omega=2*P**2*f**3/(3*H0**2)*sh
    ng=omega*3*M**2*(hb*H0)**2*P**2/(2*P*f*hb)**4
    show('Hz,Eem_GeV,Omega,ng,Sh,ASD',n,2*P*f*hb/ar,omega,ng,sh,sh.sqrt())
show('f-sum W/kg R=1nm',A('1e-18')*(2*P*edge/2)**4*shd(edge/2)/24)
p=A(17845000)
z=A(675000)
def tidal(f):return (2*P*f)**4*shd(f)/10
for n in [A(10000),z*z/(2*p)]:
    d=2*P*(p-n)
    gpp=tidal(2*p)/(4*d*d)
    gpn=tidal(p-n)/(12*d*d)
    gpz=tidal(p+z)/(8*d*2*P*z)
    gzz=tidal(2*z)/(24*(2*P*z)**2)
    show('Hz,++,+-,+z,zz event/h,plus quanta/h',n,*[3600*g for g in (gpp,gpn,gpz,gzz,2*gpp+gpn+gpz)])
# Independent angular and mode-function checks
import numpy as np
from scipy.special import spherical_jn
from scipy.integrate import quad
from scipy.optimize import brentq
def antenna(n,L,f,sep):
    t,w=np.polynomial.legendre.leggauss(n)
    u=np.sqrt(1-t[:,None]**2)*np.exp(1j*np.arange(2*n)*np.pi/n)
    a,b=u.real,u.imag
    x=2*np.pi*f*L/float(C)
    def T(mu):
        j=x*(1-mu)/2
        return (np.sinc(j/np.pi)*np.exp(-1j*j)+np.sinc((x-j)/np.pi)*np.exp(-1j*(x+j)))/2
    def integ(v):return np.sum(w[:,None]*v)/(4*n)
    resp=(((1-a*a)*abs(T(a)))**2+((1-b*b)*abs(T(b)))**2-2*(2*(a*b)**2-(1-a*a)*(1-b*b))*(T(a)*T(b).conj()).real)/8
    return np.array([integ(resp),integ(resp*np.cos(x*a*sep/L))])
assert abs(antenna(16,1,0,0)[0]-.2)<1e-14
for L,f,sep in [(4000,100,0),(39,10**6,.9),(39,2*10**6,.9),(5,15*10**6,1.5),(5,15600000,1.5)]:
    r,rx=antenna(48,L,f,sep)
    assert np.max(abs(antenna(24,L,f,sep)-[r,rx]))<1e-13
    s=float(spec(A(f))[2] if f==100 else shd(A(f)))
    print(L,f,'R,rho,diff ASD,disp ASD,cross PSD',*['%.9g'%v for v in [r,rx/r,(s*r)**.5,L*(s*r)**.5,L*L*s*rx]])
for i,expect in enumerate([45/np.pi**4,15/8*(-2/np.pi**2+9/np.pi**4)]):
    integ=quad(lambda t: ([(1-t*t)**2,t*t+3/8*(1-t*t)**2][i])*np.cos(np.pi*t),0,1)[0]*15/8
    assert abs(integ-expect)<1e-14
for f in [.003,100,20000,675000]:
    u=f/float(fr)
    D=3*spherical_jn(1,2*u)/(2*u)
    dx=(3*spherical_jn(1,2*u,True)-D)/(2*u)
    assert abs(((u*D)**2+(D+u*dx)**2)/float(spec(A(str(f)))[1])-1)<1e-10
# matter domination consistency diagnostic
from model import end,eps
def contrast(f):
    y=brentq(lambda y:.75*(y-float(end)-np.log(y/float(end)))-np.log(float(fe)/f*(1-1/y)/(1-1/float(end))),float(end),200)
    return .4*(f/float(fr))**2*float(mass/M)*(1-1/y)/np.sqrt(32*np.pi**2*float(eps(A(y))))
print('linear dust contrast first crossing Hz %.7g'%brentq(lambda f:contrast(f)-1,1000,5e5))
