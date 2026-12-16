"""Independent Bose-pressure moment and finite-band inequalities."""
from fractions import Fraction as F
from math import factorial
from flint import arb as A, ctx
import z3
ctx.prec=240
def say(*args):
    print(*[x.str(12) if isinstance(x,A) else x for x in args])

# Integrate the two radial polynomials and use Gamma(k+1)=k!.
rad=F(1,3)-F(1,5)
joint=2*(F(1,3)-F(2,5)+F(1,7))
assert rad*factorial(6)==96 and joint*factorial(8)==6144
say("radial, joint radial, Mellin and low-T factors",rad,joint,96,6144)
# Algebraic changes p=y*E, t=(1-y*y)*E*E and u=n*E/T
p,t,y,E,u,T,n=z3.Reals("p t y E u T n")
def prove(label,*h):
    s=z3.Solver()
    s.add(*h)
    res=s.check()
    print(label,res)
    assert res==z3.unsat
prove('radial Jacobian dy/dp=t/E^3',E*E==p*p+t,p==y*E,
      p*p*t*t!=(y*y-y**4)*t*E**4)
prove('joint Jacobian magnitude',p==y*E,t==(1-y*y)*E*E,
      (E*2*E*(1-y*y)+2*y*y*E*E)*p*p*t*t!=2*E**8*y*y*(1-y*y)**2)
prove('thermal Jacobian magnitude',T*u==n*E,(n*E)**8!=T**8*u**8)
# Enclose the previous printed Arb intervals in LAW-0220/stress/check.log.
M0=A("1 +/- 7e-11")
M1=A(".1471601042 +/- 1.1e-11")
r=A(".7003750576 +/- 5.3e-11")
assert r>A('.700')
norm=96*A(8).zeta()/A.pi()**2
high=A.pi()**2/45*A('.066')/(4*100**4)
bands=[]
for j,f,C in [('base',M0,A('8.386')),('tilt',(1-r)*M0+M1,A('8.386')*A('1.3'))]:
    total=norm*f
    weak=total*7/(138240*A(8).zeta())
    assert weak.overlaps(7*f/(1440*A.pi()**2))
    low=C*6144*A(10).zeta()/A.pi()**2*A('.001')**2/2
    bands.append((total-low-high,total))
    say(j,'full moment, weak coeff, low cap, high cap, fractional cap',total,weak,low,high,(low+high)/total)
    assert (low+high)/total<A('.001')
say("finite-band base minus tilt lower",bands[0][0]-bands[1][1])
assert bands[0][0]-bands[1][1]>5
