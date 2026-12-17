"""Arb calculations conditional on printed inputs. Z3 algebra independent of transport."""
from flint import arb,ctx
import z3 as z
x,y,f,g,s,k,u=z.Reals('x y f g s k u')
def test(label,expected,*terms):
 a=z.SolverFor("QF_NRA")
 a.add(*terms)
 res=a.check()
 print(label,res)
 assert res==expected
num=lambda x:9+(4-f)**2*x
den=lambda x:(4-f)**2*(1+x)
test('flat monotonic reversal',z.unsat,f<1,x<y,num(x)*(1+y)>=num(y)*(1+x))
test('flat prefit crossing',z.unsat,f<1,x>=0,s<=1,s*num(x)>=den(x))
test('flat witness',z.sat,f==.02217,s==1.09067,g>=2,g<=2.5,s*num(g*g)==den(g*g))
test('flat uncertain crossing outside',z.unsat,.02216<=f,f<=.02218,1.09066<=s,s<=1.09068,g>=0,z.Or(g<=2,g>=2.5),s*num(g*g)==den(g*g))
test('cascade survivor hazard violation',z.unsat,u>=0,k>0,x>0,y==u*x,(k*x-k*x-k*y)*(1+u)!=-k*u*(x+y))
test('same mean unequal harmonic power',z.sat,g==1,x*(1+g*g)==g*g,y*(1+4*g*g)**2==(4*g*g)**2,y>x)
test('positive power switch',z.unsat,g>0,x*(1+g*g)==g*g,y*(1+4*g*g)**2==(4*g*g)**2,(y-x)*(8*g*g-1)<0)
for bits in [128,192]:
 ctx.prec=bits
 print('bits',bits)
 a=arb('1.09067 +/- 0.00001')
 t=arb('0.02217 +/- 0.00001')
 bound=((1-a*9/(4-t)**2)/(a-1)).sqrt()
 assert bound>2 and bound<2.5
 print('flat g',bound)
 for line in open('cross.log').read().splitlines()[1:]:
  r,g,_,n,d,dG,dB,w,*rest=line.split()
  # Input rounding stress only, larger than final digit, no integration guarantee.
  g=arb(g)+arb('0 +/- 0.000005')
  N=arb('10.7819495619')/(2*arb.pi()*arb('5e-12')*g)
  width=arb('.01')/abs(arb(d)+arb('0 +/- .00000001'))
  assert N.contains(arb(n)) and width.contains(arb(w))
  print('r',r,'breaths',N,'linear 1% half-width',width)
