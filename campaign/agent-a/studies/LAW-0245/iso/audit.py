import numpy as np
from math import pi, sqrt, exp, log, gamma
from scipy.integrate import quad, solve_ivp
from scipy.special import jv
from z3 import Reals, SolverFor, Or, sat, unsat, RealVal

def out(*x):
    print(*[f"{u:.10g}" if isinstance(u,(float,np.floating)) else u for u in x])
M=2.435e27 # eV
yield0=.4374642961 # eV, LAW-0244/late
g=106.75
d=sqrt(pi*pi*g/90)
s_const=2*pi*pi*g/45
power=exp(3.044)*1.e-10
cap=power*.038/(1-.038)
C=2**.25*gamma(1.25)
D=C*sqrt(2/pi)
out("PR Ps_bound sqrtPs transfer",power,cap,sqrt(cap),D)
def f(x):return C*x**(-.25)*jv(.25,x)
def fp(x):return -C*x**(-.25)*jv(1.25,x)
x0=1.e-4
X=200
sol=solve_ivp(lambda x,u:[u[1],-u[0]-1.5*u[1]/x],(x0,X),[1-x0*x0/5,-2*x0/5],method="DOP853",atol=1e-14,rtol=1e-11)
err=max(abs(sol.y[:,-1]-[f(X),fp(X)]))*X**.75
out("Bessel at x=200 residual normRatio",err,X**.75*np.hypot(f(X),fp(X))/D)
assert sol.success and err<1.e-7
def loop(n):
    lo,hi=1/n,float(n)
    def integrand(q,direct):
        a,b=max(lo,abs(1-q)),min(hi,1+q)
        if a>=b:return 0.
        if direct:
            # mu = (1+q^2-p^2)/(2q), integrate dmu/p^3 in log p
            ang=quad(lambda z:exp(-z)/q,log(a),log(b),epsabs=1.e-11,epsrel=1.e-11)[0]
        else:ang=(1/a-1/b)/q
        return ang/q
    knots=[lo,1-lo,1,1+lo,hi-1,hi]
    def integral(direct):
        return sum(quad(lambda y:integrand(exp(y),direct)*exp(y),log(l),log(r),epsabs=1.e-10,epsrel=2.e-11)[0] for l,r in zip(knots,knots[1:]))
    F=integral(False)
    # Closed primitives on the four domains of max/min.
    funcs=(lambda q:2*log(q)-log(1-q*q),
           lambda q:-(1/lo-1)/q+log(q/(1+q)),
           lambda q:2/q+log((q-1)/(q+1)),
           lambda q:(1+1/hi)/q+log((q-1)/q))
    cuts=[lo,1-lo,1+lo,hi-1,hi]
    analytic=sum(f(b)-f(a) for f,a,b in zip(funcs,cuts,cuts[1:]))
    assert abs(F-analytic)<1.e-9*F and abs(F-4*log(n))<3/n**2
    assert abs(F-integral(True))<1.e-7*F
    return F
def limit(cos2,F,L):
    # 4*cos2*A*(1-L*A)+F*A^2=cap. Smaller positive root.
    A=2*cap/(4*cos2+sqrt(16*cos2**2+4*(F-4*cos2*L)*cap))
    assert 0 < L*A < .001 and abs(4*cos2*A*(1-L*A)+F*A*A-cap)<1.e-8*cap
    return A
for n in [1000,100]:
    F=loop(n)
    L=2*log(n)
    out("band n loop asymptotic",n,F,4*log(n))
    for mass,b2 in [(5.43157422,1.),(20.,.00039080723)]:
        m=mass*.001
        T=sqrt(M*m/d)
        q=sqrt(2*yield0*s_const*(T/sqrt(2))**3)/(m*D)
        out("mass T_H=m_GeV q_star_GeV q_over_M",mass,T*1.e-9,q*1.e-9,q/M)
        for c2 in [1.,.01,0.]:
            A=limit(c2,F,L)
            scale=2*pi*q*sqrt(A)
            out("cos2 fluctuationRMSperLog G_Hstar_GeV mean_noise",c2,sqrt(A),scale*1.e-9,L*A)
        if b2<1:
            # x^2 >= 1-B^2-L A.
            A=2*cap/(4*(1-b2)+sqrt(16*(1-b2)**2+4*(F-4*L)*cap))
            out("least sensitive 20 G_Hstar_GeV",2*pi*q*sqrt(A)*1.e-9)
        if n==1000:
            out("plateau 55 scalarPower powerRatio",55**2*m**2/(24*pi**2*M**2),55**2*m**2/(24*pi**2*M**2)/power)
            for u in [.1,1.,10.]:
                Phi=1+4*u*u
                ratio=Phi-1
                assert abs((Phi-1)**2/(4*u*u)-ratio)<1.e-12
                out("u H_E_over_m radiation_ratio_scalar_over_bath T_J_GeV",u,u/sqrt(Phi),ratio,T*sqrt(u)*1.e-9)
x,y,u,z,b,a=Reals("x y u z b a")
def check(label,tests,expected=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*tests)
    res=s.check()
    print(label,res)
    assert res==expected
unit=[x*x+y*y+z==1,z>=0,z<=.00001]
check("20_meV_radial_floor",unit+[b*b+y*y<=.000391,x*x<.999599])
check("5_meV_perpendicular",unit+[x==0,z==0,b==0,y==1],sat)
check("extra_drive_perpendicular",unit+[x==0,z==0,b==1,y==1,u==-1,x==b+u],sat)
check("unchanged_phase_energy",[u>0, x*x+y*y==1, 2*x*u+u*u==0, (x+u)**2+y*y!=1])
check("deSitter_limit",[u>0,x>0,x*x*(1+4*u*u)==u*u,2*x>=1])
check("hot_radiation_dominance",[u>=1,a==4*u*u,a<=1])
check("quasi_deSitter_limit",[u>0,z==2*(2-y)*u*u,y<=.1,a>=-.1,a<=.1,x*x*(1+z)==u*u*(1+a/2)**2,x>=.54])
