"""Fluid variational identities and necessary matching conditions."""
import sympy as s
import z3 as z
r,P,K,u=s.symbols('r P K u',positive=True)
a=r-3*P
q=1+a/(4*K)
v=(1-3*u)/(4*K)
E=q*r-K*(q-1)**2/2
Pi=q*P+K*(q-1)**2/2
def der(x):
    return s.diff(x,r)+u*s.diff(x,P)
assert s.cancel(der(E)-q-3*(r+P)*v/4)==0
assert s.cancel(der(Pi)-q*u-(r+P)*v/4)==0
assert s.cancel(der(Pi)/(E+Pi)-u/(r+P)-v/(4*q))==0
assert s.cancel(der(E)/(E+Pi)-1/(r+P)-3*v/(4*q))==0
assert s.cancel(der(Pi)-der(E)-q*(u-1)+(r+P)*v/2)==0
# Compare effective E and Pi at fixed N_g via first-order substitution.
first_r=-3*(r+P)*a/(16*K)
assert s.cancel(E-r+first_r-a*a/(32*K))==0
assert s.cancel(Pi-P+u*first_r-((r+P)*der(a*a)-a*a)/(32*K))==0
print('stress, effective density, enthalpy, causality and fixed-current correction exact')
x,t,z0=s.symbols('x t z0',positive=True)
# Reparameterize the boundary density by ρ = x^(1/(Γ−1)).
G=s.symbols('G',positive=True)
b=1/(G-1)
assert s.simplify(s.diff(x**b,x,2)-b*(b-1)*x**(b-2))==0
print('boundary exponent differentiated')
def solve(label,*args,want=z.unsat):
    check=z.SolverFor('QF_NRA')
    check.add(*args)
    res=check.check()
    print(label,res)
    assert res==want
r,P,K,u,w,alpha,gm,h,p,l=z.Reals("r P K u w alpha gm h p l")
# 16K dPi/dr and 16K dE/dr
q4=4*K+r-3*P
dPi=4*q4*u+(r+P)*(1-3*u)
dE=4*q4+3*(r+P)*(1-3*u)
reg=[K>0,r>0,P>=0,P<=r,q4>0]
solve("subconformal sound",*reg,u>=0,3*u<=1,z.Or(dPi<=0,dE<=dPi))
solve("stiff sound fails causality or health",*reg,u==1,dPi<=dE,dE>0)
solve("causal stiff threshold",*reg,3*u>1,u<1,dE>0,dPi<=dE,
      2*q4*(1-u)<(r+P)*(3*u-1))
solve("positive branch yet superluminal",*reg,K==r,P*4==r,10*u==9,dE>0,dPi>dE,want=z.sat)
solve("Einstein surface pressure must vanish",*reg,P==0,P*q4*8+(r-3*P)**2==0)
solve("physical curvature diverging power",2*gm>3,gm<2,alpha*(gm-1)==1,z.Or(alpha<=1,alpha>=2))
solve("critical bounded curvature power",2*gm==3,alpha*(gm-1)==1,alpha==2,want=z.sat)
# For a coordinate depth s>0 and Γ>=2, ln q term is at least as large as h.
solve("linear density coefficient cannot vanish",K>0,l>=0,h>0,(16*K*l+1)*p==16*K*h,p<=0)
solve("dust functional alias over all densities",K>0,r>0,32*K*w==1,w*r*r*32*K!=r*r)
