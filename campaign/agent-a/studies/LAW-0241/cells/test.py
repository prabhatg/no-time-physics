"""Deterministic FLRW backreaction, radar and count tests. No observed data."""
import math
from math import exp, sin, cos, sqrt, pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq
import sympy as sp
import z3 as z
def show(label,*args):print(label,*('%.10g'%v for v in args))
def check(label,*cs,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*cs)
    assert (a:=s.check())==expect
    print(label,a)
a,b,c,d,e,f,q,x=z.Reals('a b c d e f q x')
check('local fixed volume',a>0,b>0,a*b==1,a**4*b**4!=1)
check('contraction',a>=0,c>=0,b<=a/5,c<=a+b,c>6*a/5)
check('weighted inverse step',a>=0,b<=a/5,c<=a,a>0,c-b>6*a/5,b>=-a/5)
check('speed of light arm loss',a>0,b>0,a!=b,a**4==b**4)
check('gain confound',a>0,b>0,e>0,e<=1,q>0,q<=1,a!=b,e*a**4==q*b**4,expect=z.sat)
check('inverse offset survives',a!=0,b==a,c==4*(a-b),c==0,expect=z.sat)
check('first-order drive from unknown efficiency',q>0,q<1,a>0,b>0,e==a/b*q,e>0,e<=1,b*e==q*a,a!=b,expect=z.sat)
v,w=sp.symbols('v w',positive=True)
K=12*v*(1-v)**2
for j in [0,1,2,5,8]:
    assert sp.integrate(K*v**j,(v,0,1))==sp.Rational(24,(j+2)*(j+3)*(j+4))
A=sp.integrate(4*(1-v)**3*sp.cos(w*v),(v,0,1))
H=4*(A-sp.sin(w)/w)
assert sp.simplify(A-sp.integrate(K*sp.sin(w*v)/(w*v),(v,0,1)))==0
print('diamond harmonic expansion',sp.series(H,w,0,8))
# General weighted identity, by integration by parts
F=sp.Function('F')
assert sp.simplify(sp.diff(-4*(1-v)**3,v)*v-K)==0
def eig(j):return 24/((j+2)*(j+3)*(j+4))
def D(T):return math.fsum((-1)**j*T**(2*j)/math.factorial(2*j+1) for j in range(1,21))
def N(T):return 4*math.fsum((eig(2*j)-1)*(-1)**j*T**(2*j)/math.factorial(2*j+1) for j in range(1,21))
def inv(T,n):
    return -math.fsum((eig(2*j)-1)*eig(2*j)**k*(-1)**j*T**(2*j)/math.factorial(2*j+1) for j in range(1,21) for k in range(n))
for T in [.5,1.,1.5,2.]:
    assert abs(D(T)-(sin(T)/T-1))<1e-14
    assert abs(N(T)-float(H.subs(w,sp.Rational(T))))<1e-12
    est=inv(T,10)
    assert abs(est-D(T))<T*T/6/5**10+1e-14
    show('T nSlope free supported inverse10 bias',T,N(T),D(T)+1,D(T),est,est-D(T))
print('Constrained homogeneous integration')
def run(eps,step,n):
    r=sqrt(6)
    def rhs(_,y):
        a,h,s,u,t=y
        A=np.exp(-s/r)
        return [a*a*h,-a*u*u/2,a*u,a*(-3*h*u-3/r*A*A*(1-A*A)),a*A]
    init=[1,abs(math.expm1(2*eps))/2,-r*eps,0.,0.]
    def branch(end):
        sol=solve_ivp(rhs,(0.,end),init,method='DOP853',rtol=3e-13,atol=3e-15,max_step=step,dense_output=True)
        assert sol.success
        a,h,s,u,t=sol.y
        assert np.max(abs(3*h**2-u*u/2-.75*(1-np.exp(-2*s/r))**2))<1e-15
        return sol.sol
    minus,plus=branch(-3),branch(3)
    def car(x):return (minus if x<0 else plus)(x)
    def time(x):return car(x)[-1]
    def factor(x):
        a,h,s,u,t=car(x)
        return a*exp(-s/r)
    def eta(t):return brentq(lambda z:time(z)-t,-3,3,xtol=2e-15)
    X,W=roots_legendre(n)
    def diamond(T):
        l,h=eta(-T),eta(T)
        L=(h-l)/2
        t=L*(X+1)/2
        return L/T**4*math.fsum(g*i**3*(factor(l+i)**4+factor(h-i)**4) for i,g in zip(t,W))-1
    def radar(T,fixed):
        arm=lambda z:T/factor(z) if fixed else T
        u=brentq(lambda z:time(z-arm(z))+time(z+arm(z)),-.2,.2,xtol=2e-15)
        return time(u+arm(u))/T-1
    return np.array([[diamond(t),radar(t,False),radar(t,True)] for t in [.5,1.,1.5,2.]])
print('eps T volumeSlope freeSlope supportedSlope')
for eps in [0.,.001,-.001,.0001,-.0001,.00001,-.00001]:
    mat=run(eps,.04,64)
    mat2=run(eps,.08,40)
    assert np.max(abs(mat-mat2))<1e-9
    if eps==0:
        assert np.max(abs(mat))<1e-12
        print('flat control passed')
        continue
    for T,row in zip([.5,1.,1.5,2.],mat):
        ref=np.array([N(T),1+D(T),D(T)])
        if abs(eps)<=1e-4:assert np.max(abs(row/eps-ref))<.01
        show('sample',eps,T,*(row/eps))
    # m supplied. Unknown B half duration inferred from recovered retained count at fixed eps estimate
    t0=1.5*(1+mat[2,0])**.25
    est=mat[1,0]/N(1.)
    t1=brentq(lambda x:x**4*(1+est*N(x))-t0**4,1.,2.)
    show('B half true naive corrected and ampFit',1.5,t0,t1,est)
print('coarse and fine checks passed')
factor=N(1)/N(2)
show('rival frequency double: amplitude ratio, B response, supported response',factor,factor*N(3),factor*D(2))
for counts in [1.e8,1.e10]:
    err=sqrt(3*math.log(400)/counts)
    # two separate panels T=1 and T=1.5 with equal *flat* count designs by known thinning
    eps=1.e-4
    dC=math.sqrt(3*math.log(400)*(1+N(1)*eps)/counts)/N(1)
    dB=math.sqrt(3*math.log(400)*(1+N(1.5)*eps)/counts)
    arm=abs(D(2))*dC
    # linearized for clock inversion
    clock=(dB+N(1.5)*dC)/(4*(1+eps*N(1.5))+1.5*eps*float(sp.diff(H,w).subs(w,sp.Rational(3,2))))
    show('flat count Chernoff99 half-envelope amplitude Brelative armDeviation',counts,err,dC,clock,arm)
# Intrinsic scalar amplitude and shot noise consistency at parent heating ceiling
M,m=2.435e27,.020
rho=9.7125e-12
R=2.775132948e19
eps=math.sqrt(rho/(3*M*M*m*m))
for T in [1,1.5,2]:
    count=2*pi/3*R*(T/m)**4
    sn=eps*abs(N(T))*math.sqrt(count)
    show('DM benchmark T eps flatMean signed SNR 1sigmaIndependentCells',T,eps,count,sn,sn**-2)
