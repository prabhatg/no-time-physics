from flint import arb as A,ctx
import z3 as z
ctx.prec=120
_,v,c,t=open('calibrate.log').readlines()[1].split()[1:]
C=(A(int(c))+A(0.5,0.5))/10**18
for h in range(6,18):
 a=A(1)/2**h
 x=1-(-C/(2*a*a)).exp()
 E=-(1-3*x/8).log()/(4*a)
 print(h,int((E*10**7).lower().floor().unique_fmpz()),int(E>1))
d,g,e,a,k=z.Reals('d g e a k')
s=z.SolverFor('QF_NRA')
s.add(d>0,g>0,e>0,a>0,k>0,d*(3*e+8*k*g)==2*k*g*e,d<=a,e>8*a, k*g>3*a)
# d≤a and e≥8a imply πG≤3a
assert s.check()==z.unsat
print('contact bound',s.check())
