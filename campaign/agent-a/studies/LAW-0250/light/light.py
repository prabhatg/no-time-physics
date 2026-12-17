from flint import arb,ctx
from z3 import Reals,Solver,unsat,sat
ctx.prec=176
r,p,z,t,b,g=Reals('r p z t b g')
def q(label,status,*constraints):
 s=Solver();s.set(timeout=4000);s.add(*constraints)
 k=s.check()
 print(label,k)
 assert k==status
def emit(name,*vals):print(name,*(v.str(12) for v in vals))
M=arb('2.435e27')
H=arb('.064')*arb('.005')
P=arb('2.10e-9')
pi=arb.pi()
A=3*M**2*H**2
emit('V GeV, H eV, r_tensor',A.sqrt().sqrt()/10**9,H,2*(H/pi/M)**2/(P*(1+4*arb('.064')**2)))
for l in [arb('.0175'),arb('.0175','.002')]:
 c=2**l*(l+arb('1.5')).gamma()/arb('1.5').gamma()
 d=c*H/(2*pi*P.sqrt())
 s=d/l
 sw=s*(l*arb('22.5','7.5')).exp()
 mass=l*(3+l)
 a=3*H**2/(4*M**2)
 gate=H/sw
 emit('lambda, mass2/H2 abs, s* eV, switch eV, fNL, g floor, quartic product',l,mass,s,sw,5*l/6,gate,a*(sw/H)**2)
 assert mass<1 and a*(sw/H)**2<arb('1e-49')
 assert 5*l/6<arb('.017')
 # Sigma at the exit when curvaton alone accounts for the amplitude, r_D<=1
 curv=2*d/3*(l*arb('22.5','7.5')).exp()
 rho=(10**13*curv)**2/2
 # Fixed visible g*=gs equal, cancel between growth and cooling.
 te=(30*A/(pi*pi*arb('106.75'))).sqrt().sqrt()
 cap=rho/A*te/arb('5e6')
 emit('curvaton cap eV at rD=1, Tvis GeV, rho_sigma/rad at decay per rD^2',curv,te/10**9,cap)
 assert 4*cap<arb('1e-15')
 emit('switch endpoints enclosure eV',sw.lower(),sw.upper())
for beta in [arb('.038'),arb('.00095'),arb('.00107')]:
 emit('beta, allowed abs((1-p)/rD-1)',beta,(beta/(1-beta)).sqrt()/3)
q('mass jump insufficient',unsat,r>0,r<=1,z>=0,z<=1.e-15*r*r,r*(4+3*z)==3*z)
q('bounded direct gate',unsat,g>=1,b>=0,b<=1,t>=0,t<=1.e-49,g*g<=b*t)
q('sudden decay bispectrum',unsat,r>0,r<=.08,12*r*z==15-20*r-10*r*r,z<=10)
q('all cold earlier',unsat,b*10==9,b<=.038)
q('cold from decay only',unsat,r>0,r<=.989,p==0,r*z==3*(1-p-r),b*(1+z*z)==z*z,b<=.00095)
q('mixed cancellation',sat,r==.5,p==.5,r*z==3*(1-p-r),b*(1+z*z)==z*z,b==0)
q('uncorrelated gives weaker limit',sat,r==.95,p==0,r*z==3*(1-p-r),b*(1+z*z)==z*z,b<=.038,b>.00107)
