"""Forward calculation: enclosed energy integral and discrete pressure/lapse TOV solver."""
import math
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from common import *

class Model:
    def __init__(self,c,a):
        self.c,self.a=c,a
        n=512
        x=np.linspace(1.,0.,n+1); h=-1/n
        state=np.array([0.,math.log(math.sqrt(1-2*c))]); profile=[state.copy()]
        def gradient(x,y):
            p=y[0]; m=self.mass(x)
            dnu=(m+4*math.pi*x**3*p)/(x*(x-2*m)) if x>1e-12 else 0.
            return np.array([-(self.rho(x)+p)*dnu,dnu])
        for t in x[:-1]:
            d1=gradient(t,state);d2=gradient(t+h/2,state+h*d1/2)
            d3=gradient(t+h/2,state+h*d2/2);d4=gradient(t+h,state+h*d3)
            state=state+h*(d1+2*d2+2*d3+d4)/6;profile.append(state.copy())
        self.grid=CubicSpline(x[::-1],np.asarray(profile)[::-1],axis=0)
    def rho(self,x):
        return self.c*(1-self.a*x*x)/(4*math.pi*(1/3-self.a/5))
    def mass(self,x):
        return self.c*(x**3/3-self.a*x**5/5)/(1/3-self.a/5)
    def P(self,x): return self.grid(x)[0]
    def N(self,x): return math.exp(self.grid(x)[1])
    def L(self,x): return 1/math.sqrt(1-2*self.mass(x)/x) if x else 1.


def flight(o,lo):
    E=o.N(1.)
    def kernel(t,proper):
        r=1.-(1.-lo)*t*t; N=o.N(r)
        if t<1e-7:
            slope=o.c/(1.-2*o.c)
            return math.sqrt(2*(1-lo)/slope)*o.L(1.)*(1 if proper else 1/E)
        root=math.sqrt((E-N)*(E+N))
        return 2*(1-lo)*t*o.L(r)*(N if proper else E/N)/root
    tau=quad(kernel,0,1,args=(True,),epsabs=1e-9)[0]
    tt=quad(kernel,0,1,args=(False,),epsabs=1e-9)[0]
    ret=quad(lambda x:o.L(x)/o.N(x),lo,1)[0]
    return tau,E*(tt+ret)


def observables(kind,o,x,alternative):
    if kind=='T140':
        ratio=o.N(x)/o.N(1)
        matter=ratio*(1+.2*o.P(x)/o.rho(0)) if alternative else ratio
        return {'spring':np.exp(2j*TAU*(ratio-1)), 'doublet':np.exp(4j*TAU*(matter-1))}
    if kind=='T141':
        tau,recv=flight(o,x)
        return {'falling_phase':np.exp(1j*tau),'receipt_phase':np.exp(2j*recv),'proper_interval':tau,'receipt_interval':recv}
    if kind=='G203':
        rod=quad(o.L,x,1)[0];radar=2*o.N(1)*quad(lambda r:o.L(r)/o.N(r),x,1)[0]
        return {'rod_excess':rod-(1-x),'radar_excess':radar-2*(1-x)}
    if kind=='G204':
        if x>1: m=o.c;p=rho=0.
        else: m=o.mass(x);p=0. if alternative else o.P(x);rho=o.rho(x)
        radial=2*m/x**3-4*math.pi*(rho+p); tang=-m/x**3-4*math.pi*p
        return {'radial':radial,'transverse':tang,'trace':radial+2*tang}
    pre=TAU*(1/math.sqrt(1-6*o.c/x)-1) if not alternative else 3*TAU*o.c/x
    z=(1/math.sqrt(1-2*o.c)-1) if not alternative else o.c
    return {'apsidal_excess':pre,'surface_z':z}


def sirius(k):
    s=json.loads(Path('star-input.json').read_text())
    c=s['c_km_s'];mu=k*s['solar_GM_km3_s2']*s['mass_solar']/(c*c*s['solar_R_km']*s['radius_solar'])
    dv=c*mu/(1-2*mu)**1.5
    a=dv*s['mass_error']/s['mass_solar'];b=dv*s['radius_error']/s['radius_solar']
    return c*math.expm1(-.5*math.log1p(-2*mu)),c*mu,math.hypot(a,b),abs(a-b),a+b


def main():
    kind=Path('experiment.txt').read_text().strip(); rows=[]; k=kfit()
    for s in STRENGTHS:
        for model,a,alt in modelfor(kind):
            o=Model(s*k,a)
            for x in ((1.75,3.) if kind=='G205' else POINTS+((1.6,) if kind=='G204' else ())):
                for obs,z in observables(kind,o,x,alt).items():
                    re,im=term(z)
                    rows.append(dict(key=key(s,x,obs),model=model,obs=obs,real=re,imag=im))
    write('predictions.csv',rows)
    if kind=='G205':
        gr,lin,sd,sdlo,sdhi=sirius(k)
        write('star-forecast.csv',[dict(model=model,cz_km_s=v,mr_sigma=sd,mr_sigma_min=sdlo,mr_sigma_max=sdhi) for model,v in [('GR',gr),('linear',lin)]])
if __name__=="__main__":main()
