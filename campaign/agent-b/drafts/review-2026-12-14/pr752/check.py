# Agent B independent checks for LAW-0355 (#752)
import sympy as sp, mpmath as mp
mp.mp.dps=30
r=sp.symbols('r',positive=True)
f=4*sp.pi*r**2-6*sp.pi*r**3+8*r**4-r**5
print("1. Cube difference distance density and the gate response")
p=1-sp.integrate(f*(1-r)**2,(r,0,1)); dp=-8*sp.integrate(f*r*(1-r),(r,0,1))
print(" p =",sp.nsimplify(p),"=",sp.N(p,12)," p' =",sp.simplify(dp)," eta =",sp.N(dp/p,12)," eta/3 =",sp.N(dp/(3*p),12))
# Monte Carlo cross-check of p and of the 1D distance law
import numpy as np
rng=np.random.default_rng(355)
x=rng.random((2_000_000,2,4)); d=x[:,0]-x[:,1]
rr=np.sqrt((d[:,1:]**2).sum(1)); dt=np.abs(d[:,0])
print(" Monte Carlo spacelike fraction",round(float((dt<rr).mean()),5),"(exact",round(float(sp.N(p)),5),")")
print("2. Moment identity: integrate by parts on compact test data (2D, axis i=1)")
t,y=sp.symbols('t y',real=True)
g=sp.exp(-t**2-y**2)
T00,T10,T01,T11=(1+t)*g,(t*y+2)*g,(y**2-t)*g,(3+t*y**2)*g   # mixed components T^mu_nu, arbitrary
Q0=sp.diff(T00,t)+sp.diff(T10,y); Q1=sp.diff(T01,t)+sp.diff(T11,y)
lhs=sp.integrate(sp.integrate(t*y*(sp.diff(Q0,y)-sp.diff(Q1,t)),(t,-sp.oo,sp.oo)),(y,-sp.oo,sp.oo))
rhs=sp.integrate(sp.integrate(T00-T11,(t,-sp.oo,sp.oo)),(y,-sp.oo,sp.oo))
print(" lhs - rhs =",sp.simplify(lhs-rhs))
print(" von Laue check: for conserved compact data every integral of T^mu_nu vanishes, so a nonzero matter value needs a second sector")
print("3. Interaction matching constant")
Dlt=(4*sp.log(4)-6*sp.log(3))/(48*sp.pi**2)
IX=sp.Rational(1,3)*(1*(0-1)*2+4*(sp.log(4)-1)); IY=sp.Rational(1,3)*(2*3*(sp.log(3)-1))
print(" mean x(log x - 1) difference /16pi^2 =",sp.N((IX-IY)/(16*sp.pi**2),10)," A's Delta =",sp.N(Dlt,10))
print("4. Exponent offsets in stress.log are fixed by differencing")
for a,b in ((1.92753,2.92753),(2.92753,3.92753)): print("  ",b-a)
print("5. Near-null onset scaling N^-1/4 vs N^-1/2 from 65,536 to 262,144 events:",round(4**-0.25,4),"vs",round(4**-0.5,4))
