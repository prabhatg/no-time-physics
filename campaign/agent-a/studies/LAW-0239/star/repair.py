"""Weak Jordan free-boundary energy checks and surface smoothing."""
from math import pi, sqrt, exp, gamma
from scipy.integrate import solve_ivp
from scipy.special import gammainc
import z3 as z
import sympy as s
r,P,rho,g,eta,etap=s.symbols('r P rho g eta etap')
pr=-rho*g
# D=3eta+r eta'. Integrate the 6 eta eta' cross term.
assert s.expand(P*r**2*(3*eta+r*etap)**2
                -3*(pr*r**3*eta**2+3*P*r**2*eta**2+2*P*r**3*eta*etap)
                -(P*r**4*etap**2+3*rho*g*r**3*eta**2))==0
gr,dr,x,xr=s.symbols('gr dr x xr')
# -2 rho g xi D - rho' g xi² and total derivative.
assert s.expand(-2*r**2*rho*g*x*(xr+2*x/r)-r**2*dr*g*x*x
                +s.diff(r**2,r)*rho*g*x*x+r**2*(dr*g*x*x+rho*gr*x*x+2*rho*g*x*xr)
                -r**2*rho*(gr-2*g/r)*x*x)==0
print('two radial integrations by parts checked')
def check(title,*terms):
    S=z.SolverFor('QF_NRA')
    S.add(*terms)
    res=S.check()
    print(title,res)
    assert res==z.unsat
wp,c,u,d,e,v,j,X,Y=z.Reals("wp c u d e v j X Y")
check("radial energy floor",wp>0,c>=0,u>=0,u<=3*c,d>=0,d<=z.RealVal("0.0000000012"),
      e>=0,e<=z.RealVal("1e-24"),wp>=(1-d)*c+u, v<=e*wp,
      wp-u-v<z.RealVal(".2499999997")*wp)
check("dipole pair identity",u>0,v>0,X*X*v*v+Y*Y*u*u<2*X*Y*u*v)
check("higher multipoles",wp>0,u<=wp,u>=0,5*j<=3*u,v<=z.RealVal("1e-24")*wp,
      wp-j-v<z.RealVal(".3999999999")*wp)
mR=6.957e8*.020/(197.32698046e-9)
print('mR',format(mR,'.12g'))
for C in [6,100]:
    eps,delta=3*C/mR**2,8*C**2/mR
    print('concentration eps delta radial margin',C,*[format(v,'.14g') for v in [eps,delta,1-3/(4-delta)-eps]])
    assert eps<1e-24 and delta<1.2e-9
# Newtonian Lane-Emden check, decoupled scalar limit.
def rhs(t,b):
    f,h=b
    return [h,-max(f,0)**1.5-2*h/t]
def event(t,b):return b[0]
event.terminal=True
t0=1e-6
out=solve_ivp(rhs,[t0,10],[1-t0*t0/6,-t0/3],events=event,method='DOP853',rtol=1e-11,atol=1e-13,max_step=.02)
assert out.success and out.status==1
R=out.t[-1]
B=-out.y[1,-1]*R
C=R**2/(3*B)
assert 5<C<6
print('Newtonian reference radius, surface slope times radius, concentration',*[format(x,'.10g') for x in [R,B,C]])
print('locally planar smoothed surface density / rho_c',format(.5*gamma(2.5)*(B/mR)**1.5,'.10g'))
for d in [.01,.1,1.,10.]:
    print('lost depth / range, fraction of leading surface trace lost',d,format(gammainc(2.5,d),'.10g'))
# Leading uniform, low-transfer dust exchange in nuclear matter
hc=197.32698046
M=2.435e21
m=.020e-6
print('uniform dust exchange n0 [MeV/fm^3], energy per particle [MeV]')
p=-(939.56542194*.16)**2*hc**3/(12*M**2*m**2)
print(format(p,'.10g'),format(p/.16,'.10g'))
# A posteriori analytic bounds on the weak free equilibrium construction.
L=7.3
ma=mR/R
eps=1/(3*ma**2)
A=1-1e-8
I=1.2*A**2.5
J=(6**1.5)*pi*A**3/32
print('dimensionless box, weighted contraction, I, J, I-J/L, C ceiling',
      *[format(z,'.11g') for z in [L,1.5/4+3*eps*exp(2*L),I,J,I-J/L,L**3/(3*J)]])
assert 1.5/4+3*eps*exp(2*L)<.376 and eps<1e-8 and I-J/L>1 and L**3/(3*J)<100
print('max error vs Newton enthalpy and upper root error from slope')
err=eps*exp(2*L)/(1-.376)
print(format(err,'.10g'),format(err*L**2/J,'.10g'))
assert ma>1.9e13
print('joint eps,delta ceilings for fixed ma>=1.9e13',format(L/(J*(1.9e13)**2),'.9g'),format(8*L**5/(9*J**2*1.9e13),'.9g'))
assert L/(J*(1.9e13)**2)<1e-24 and 8*L**5/(9*J**2*1.9e13)<1.2e-9
