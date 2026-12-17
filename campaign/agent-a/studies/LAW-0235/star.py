"""Weak static response. Coupled nonlinear radii kept exact at leading order."""
from math import sqrt
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
p=.0086543123993
c=p/(1-2*p)
hc=1.973269804593025e-7
au=149597870700.
Rs=6.957e8
eps=2.12e-6
critical=.532246590129429
Lmax=2.424801480176076
def load(u,v):
    E=c*(u**3+v**3-2)
    P=c*(2-u*u-v*v)
    return (9*(1-1/v)+(2-v)*E/v**2-3*P/v)/3
def state(v):
    u=brentq(lambda u:load(u,v),.99,6,xtol=1.e-14)
    L=load(v,u)
    T=c*(u**3+v**3-2)
    D=(T+3*c*(2-u*u-v*v))/2
    y=np.array([u,v])
    Y=y*y
    K=np.diag(Y*y*(3+2*D/y))+3*c*np.outer(Y,Y)
    G=np.diag(y*(3-(4*T-2*D*y)/(3*y)))+c*np.outer(Y,Y)*(2/y[:,None]+2/y-1)
    return L,u,np.linalg.eigvalsh(G)[0],np.linalg.eigvalsh(K)[0]
def solution(L):
    v=brentq(lambda v:state(v)[0]-L,critical,1,xtol=1.e-14)
    _,u,g,k=state(v)
    ratio=(1-1/u)/L
    return u,v,1+ratio,1-ratio,g,k
def report(*a):
    print(*[x if isinstance(x,str) else f'{x:.10g}' for x in a])
def trial(L):
    m=sqrt(2*eps/L)*hc/Rs
    report('uniform sphere, L, required m eV, mR',L,m,m*Rs/hc)
    u,v,f,h,g,k=solution(L)
    report('u v phi boost psi boost minG minK, central pressure fraction',u,v,f,h,g,k,eps*f/2)
    def force(x):return solution(L/x**3)[2]
    cal=force(3.)
    for x in [1,1.5,2,3,6]:
        red=quad(lambda s:force(s)/s**2,1,x,epsabs=1e-10)[0]
        report('r/R acceleration/GR, redshift R to r, GR ref, gamma slope',x,force(x)/cal,eps*red,cal*eps*(1-1/x),2/force(x)-1)
    report('grazing bend rad, GR calibrated, gamma from calibrated angle',4*eps,4*eps*cal,2/cal-1)
    report('center to surface redshift, GR',eps*f/2,eps*cal/2)
if __name__=='__main__':
    report('p, c, gamma dilute',p,c,(2+p)/(4-p))
    for q in [1.,.5,2.]:
        R=Rs*q
        report('fixed compactness R, necessary m center, static, leading',R,*[hc*sqrt(2*eps/d)/R for d in (11/(3*.97),3.5,Lmax)])
    print('m[eV], mR, L, T at w=.01, formal radial rV and fold (AU), vacuum Lambda3 eV')
    for m in [1.36e-32,3.17e-28,4.23e-15,.005,.015]:
        z=m*Rs/hc
        L=2*eps/z**2
        rv=(2*eps*Rs*(hc/m)**2)**(1/3)
        report(m,z,L,2.91*L,rv/au,rv/au/Lmax**(1/3),(m*m*2.435e27)**(1/3))
    for L in [.1,1.8,2.4]:trial(L)
    print('L u v boost slip minG minK')
    import sys
    with open(sys.argv[1] if len(sys.argv)>1 else 'branch.csv','w') as out:
        out.write('L,u,v,force,gamma,minG,minK\n')
        for v in np.linspace(1,critical,301):
            L,u,g,k=state(v)
            f=1+(1-1/u)/L if L else (4-p)/3
            row=[L,u,v,f,2/f-1,g,k]
            if v in [1,critical]:report(*row)
            out.write(','.join(f'{q:.10g}' for q in row)+'\n')
