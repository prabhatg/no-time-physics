from solve import *
import z3 as z
xi=z.Real('xi')
u=xi/10**12
den=1-5*u/8
lim=z.Q(1,10**13)
S=z.Solver()
S.add(den>0,z.Abs(3*u/4)<=lim*den)
def query(cond,want):
 S.push(); S.add(cond); got=S.check();print(cond,got);assert got==want;S.pop()
query(z.Abs(xi)>=z.Q(133334,10**6),z.unsat)
for sign in [1,-1]:query(xi==sign*z.Q(133333,10**6),z.sat)
# exterior limit, difference in fractional acceleration absent for every coupling
E=z.Solver();E.add(0*xi!=0);print('Ricci-flat signal',E.check());assert E.check()==z.unsat
pi=A.pi()
alpha=1/A('137.036')
pr('Maxwell floor',pi*alpha/4)
assert pi*alpha/4<A('.01')
r=A('3.143081411','4e-10')
k=A('.0652038379215')*r.sqrt().sqrt()
pr('k/MP, density needed for k=MP in MP^4, Lambda/MP^2',k,A('.0652038379215')**-4,8*pi*r)
assert k<A('.09')
# Outward rounded mass boxes in GeV from species/bounds.log
m=A('.000510999','1e-9')
a=A('8.292849387e14','8e4')
b=A('1.1645666498e18','8e7')
coeff=-(pi*pi-A(29)/3)/(3*(pi*pi-9))
box=coeff*(18*(m/a)**4+(51+A(11)/15)*(m/b)**4)
pr('heavy correction coefficient in alpha/pi and fractional width',box,box*alpha/pi)
assert abs(box*alpha/pi)<A('1e-75')
