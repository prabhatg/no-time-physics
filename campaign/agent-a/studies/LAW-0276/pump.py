"""Weak probe on exact de Sitter. v=J=M=H=1 in normalized linear coefficients only."""
from math import pi,sin,cos
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
import numpy as np
import sympy as s
d,k,r=s.symbols('d k r',real=True)
x=1-d
C=s.cos(k*d);S=s.sin(k*d)/k;D=(S-d*C)/k**2
f=x*S+D;g=x*S
b=r*x+(1-r)*x*x/2
p=x*x;h=s.diff(b,d)
def zero(t):
    assert s.simplify(s.expand(t))==0
for F,m in [(b,2),(g,2),(f,0)]:
    zero(s.diff(F,d,2)+2/x*s.diff(F,d)+(m/x**2+(0 if F==b else k*k))*F)
A=p*s.diff(f,d)+h*s.diff(g,d)
B=p*f+h*g
V=2*b*g
E=x*x*A+V;P=x*x*A-V
pot=-(A+V/x**2+3*B/x)/(2*k*k)
zero(s.diff(pot,d)+pot/x-B/2)
zero(s.diff(E,d)+3/x*(E+P)+k*k*x*x*B)
zero(s.diff(B,d)+2*B/x-P/x**2)
zero(s.diff(pot,d,2)+3*s.diff(pot,d)/x+3*pot/x**2-P/(2*x**2))
print('Two wave equations, energy, momentum and scalar Einstein constraints passed.')
val=s.lambdify((d,k,r),[D,E,P,E+3*P,B,pot,B/2-pot/x,V],'math',cse=True)
def run(K,R,T):
    def O(t,y):
        u=1-t;a,da,l,dl,b0,db,phi,los=y
        B=u*u*a+db*l
        dp=B/2-phi/u
        return [da,-2*da/u-K*K*a,dl,-2*dl/u-(K*K+2/u**2)*l,db,-2*db/u-2*b0/u**2,dp,2*dp*(cos(K*(T-t))-1)]
    iv=solve_ivp(O,(0,T),[0,1,0,1,(1+R)/2,-1,0,0],method='DOP853',max_step=.005,atol=1e-14,rtol=1e-12)
    assert iv.success
    a,da,l,dl,b0,db,phi,los=iv.y[:,-1]
    D0,E0,P0,F0,B0,pt,dp,V0=val(T,K,R)
    err=max(abs(phi-pt),abs(a-l-D0),abs((1-T)**2*((1-T)**2*da+db*dl)+2*b0*l-E0))
    direct=quad(lambda t:-2*K*val(t,K,R)[5]*sin(K*(T-t)),0,T,epsabs=1.e-13)[0]
    # independent check using integration by parts
    assert max(err,abs(los-direct))<1e-10
    print('k/pi r D rho p active momentumPotential metric photonContrast vacuum',
          *(('%.10g'%u) if abs(u)>1e-12 else '0' for u in (K/pi,R,D0,E0,P0,F0,B0,pt,direct,V0)))
    return F0,direct
for K in [2*pi,4*pi,6*pi,2*brentq(lambda t:sin(t)-t*cos(t),pi,1.5*pi)]:
    a=run(K,1,.5);b=run(K,-3,.5)
    print('opposite focusing, photon signs',a[0]*b[0]<0,a[1]*b[1]<0)
