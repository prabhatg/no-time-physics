from math import pi, sqrt, cos, exp, sinh, sin
from cmath import sqrt as csqrt, sin as csin, cos as ccos
def line(*args):
    print(*[f'{x:.10g}' if isinstance(x,float) else x for x in args])
R,w,a,b,X=.1e1,.25,.1,.15,.01
GM=.005*b/(4*160)
g=GM*a*a/(2*w*R**5)
gr=.4*GM*a*a*w**4
gi=1e-6*w
T=pi/(200*g)
S=(0,1,6,100,500)
def survival(C,delta=0,rho=1):
    z=g*C-1j*gr*rho/2
    l=csqrt(z*z+(delta/2)**2)
    v=ccos(l*T)+1j*delta/2*csin(l*T)/l if l!=0 else 1
    return abs(v)**2*exp(-(gr+gi)*T)
line("GM g1 gamma_rad gamma_loss T T/R dT",GM,g,gr,gi,T,T/R,gr*T/2)
line("C g/w survival_rho1 survival_rho0 detuned(1e-3 w) exact_classical_no_loss RWA_no_loss")
for C in S:
    v=survival(C)
    assert abs(v-exp(-(gr+gi)*T)*(cos(C*g*T)**2+sinh(gr*T/2)**2))<1e-13
    f=[w*sqrt(1+h*2*C*g/w) for h in (1,-1)]
    u=(sum(cos(k*T) for k in f)/2)**2+(sum(k*sin(k*T)/w for k in f)/2)**2
    line(C,g*C/w,v,survival(C,rho=0),survival(C,.001*w),u,cos(C*g*T)**2)
line("G M sigma0 n E_A free_rms_floor orbit_sigma QCM_locked_spring P(error|0,1,6,100,500) detuned100")
for G in [3.39927]+[10.**(-j) for j in range(12,25,2)]:
    M=GM/G
    n=M*w*X*X/2
    def err(C,d=0):
        dark=exp(-.9*n*survival(C,d))
        return .0005+.999*(1-dark if C==100 else dark)
    line(G,M,sqrt(1/(2*M*w)),n,n*w,sqrt(T/(2*M)),sqrt(1/(2*M*sqrt(4*GM))),1/(2*M*.01**2),*[err(C) for C in S],err(100,.001*w))
line("free drift gate time (Newton) orbit freq Newton relative inspiral Newton")
line(sqrt(.02/(4*GM)),sqrt(4*GM),64/5*GM*(4*GM)**2*T)
line("C100 idealized dark threshold leakage. max mean allowed and relative g error (rho=1) at 1e-12")
from math import log, asin
lmax=-log(1-.0095/.999)
line(lmax,2/pi*asin(sqrt(lmax/(.9*(GM/1e-12)*w*X**2/2*exp(-(gr+gi)*T))-sinh(gr*T/2)**2)))
line("Newton Yukawa actual parent linear force F, F+R F', orbit freq, epicycle^2")
for sign in [1,-1]:
    f=k=1.
    for p,q in [(13.1779289617,sign*57.7746650376),(13.4100382829,56.7746650376)]:
        x=sqrt(p)
        f+=4*q*(1+x)*exp(-x)/3
        k+=4*q*(1+x-p)*exp(-x)/3
    line(f,k,sqrt(4*GM*f),4*GM*k)
