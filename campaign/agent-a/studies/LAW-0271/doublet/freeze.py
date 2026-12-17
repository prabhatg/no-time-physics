from math import pi,sqrt,log,exp
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import kve
from functools import lru_cache
F=2.435e18
m=1100.
v=246.
y=.02549897756
mz=91.19
x=mz/m
rad=m/(4*pi*(59*5/3+29.57))*quad(lambda t:2*(1+t)*np.log1p(x*x*(1-t)/t**2),0,1,epsabs=1e-12,epsrel=1e-12)[0]
assert abs(rad-.34318013205)<1e-10
def spec(tag):
    N=10000.;a=b=0.
    if tag=='old':a=y
    if tag=='low':N=1368.44355;a=.005645369
    if tag in ['sym','opposite','half','quarter']:
        N=9059.320649
        a=y/sqrt(2)/dict(half=2,quarter=4).get(tag,1)
        b=-a if tag=='opposite' else a
    h=v/sqrt(2)
    mat=[[0,m,a*h],[m,0,b*h],[a*h,b*h,N]]
    M,U=np.linalg.eigh(mat)
    i=np.argsort(abs(M))
    M=abs(M[i])
    if tag=='sym':assert abs(M[1]-M[0]-.0024717788745)<1e-11
    d=1-U[2,i]**2
    c=m+(0 if tag=='deg' else rad)
    return np.r_[M[:2],c,c,M[2]],np.r_[d[:2],1.,1.,d[2]],np.full(5,2.)
alpha3=1/(8.47+7*log(m/mz)/(2*pi))
def kernel(qcd,run,D):
    W=.65**2;Y=.36**2
    if run:
        W=4*pi/(29.57+19/6*log(m/mz)/(2*pi))
        Y=4*pi/(59*5/3-41/6*log(m/mz)/(2*pi))
    a=alpha3/pi*qcd
    A=(3*W**2+2*W*Y+Y**2)/16/(16*pi*m*m)
    Ao=(4*W*Y)/16/(16*pi*m*m)
    B=((6.25+4.5*a)*W**2+(10.25+5.5*a)*Y**2)/4/(32*pi*m*m)
    Bo=(6.25+4.5*a)*W**2/2/(32*pi*m*m)
    V=(Ao+Bo)/2
    R=np.array([[A,B,V,V,0],[B,A,V,V,0],[V,V,0,A+B,0],[V,V,A+B,0,0],[0.,0,0,0,0]])
    exact=((81+54*a)*W**2+12*Y*W+(43+22*a)*Y**2)/(2048*pi*m*m)
    assert abs(R[:4,:4].mean()/exact-1)<1e-13
    return R*np.outer(D,D),exact,(A+Ao)/2
# late bare and shifted fine 4800 release ratios [visible,soft,hard,g,g_s]
def stress(values):
    V,S,A,G,GS=values
    return (S+A)*G/(V*86.25)*(86.25/GS)**(4/3)
H0=stress([.95735379,.03541726,.0072289521,128.49227,127.52345])
H1=stress([.86463405,.12883331,.0065326397,127.98739,127.07563])
def solve(tag='sym',qcd=True,run=False,rate=1.,extra=H0,tol=2e-8):
    M,D,n=spec(tag)
    R,b,c=kernel(qcd,run,D)
    if tag=='scalar':
        M,n,R=M[:1],np.array([4.]),np.array([[c]])
    u=M/M[0]
    g=86.25
    scale=F*M[0]*2*pi*pi*g/45/(pi*sqrt(g*(1+extra)/90))
    def stats(x):
        bessel=kve(2,x*u) if x<1e5 else np.sqrt(pi/(2*x*u))*(1+15/(8*x*u)+105/(128*(x*u)**2))
        w=n*u*u*bessel*np.exp(-x*(u-1))
        tot=w.sum();w/=tot
        return (45/(4*pi**4*g))*x*x*exp(-x)*tot,scale*rate*w@R@w
    def ode(t,Y):
        x=exp(t);z,y=stats(x)
        return [y/x*(z*z*exp(-Y[0])-exp(Y[0]))]
    def event(t,Y):
        return exp(Y[0])-2*stats(exp(t))[0]
    sol=solve_ivp(ode,(log(14),log(500)),[log(stats(14)[0])],method='Radau',rtol=tol,atol=1e-12,events=event)
    assert sol.success
    xf=exp(sol.t_events[0][0])
    tail=quad(lambda a: stats(1/a)[1]/(scale*b),0,1/500,epsabs=1e-12,points=[1e-6,1e-5,1e-4])[0]
    Y=1/(exp(-sol.y[0,-1])+tail*scale*b)
    return [M[0],stats(xf)[1]/scale,xf,2.742e8*M[0]*Y]
print('rad alpha3 Rbare Rshift',*['%.10g'%a for a in [rad,alpha3,H0,H1]])
print('tag lightest sigma_eff_at_xf xf Omega_h2')
def row(label,*args,**kwargs):
    result=solve(*args,**kwargs)
    print(label,*['%.10g'%a for a in result])
    return result[-1]
for tag in ('deg','unsplit','old','low','opposite','half','quarter','sym','scalar'):
    row(tag,tag)
for name,value in [('noExtra',dict(extra=0)),('shifted',dict(extra=H1)),('noQCD',dict(qcd=False)),('runGauge',dict(run=True)),('runGaugeNoExtra',dict(run=True,extra=0)),('faster',dict(rate=1.2)),('slower',dict(rate=.8))]:
    row(name,**value)
assert abs(row('fine',tol=2e-9)/solve()[-1]-1)<1e-4
