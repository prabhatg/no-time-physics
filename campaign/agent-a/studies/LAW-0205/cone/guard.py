from sympy import symbols, cancel, diff, log
from z3 import *
x,y,u,l=symbols('x y u l')
b=l+y
p=(1-x*x+u/2)*log(b)-2*x*l-x/b+u*u/(4*b*b)
h=1-(x+y)**2+y*l+x*(l-y)/u
assert cancel((((diff(p,y)+y/l*diff(p,l))*l-h)).subs(u,l*l-y*y))==0
z=SolverFor('QF_NRA')
d,s,w,e,r,p,c,k=Reals('d s w e r p c k')
for rule in [(d>0,d*s==w-e,d*r==w,s==r,e!=0),
             (e>0,2*e*w==0,w!=0),
             (p>=4,k>=0,k<=2,c>=-1,c<=1,1+p*p+k*k-2*p*k*c<p*p/4),
             (p>=4,c>=-1,c<=1,2*p*p*(1-c*c)>2*(1+p*p*(1-c*c))),
             (p>=4, 2*p*p < p*p+1)]:
 z.reset();z.add(*rule)
 assert z.check()==unsat
print("radial primitive, threshold-only equivalence, large-momentum inequalities verified")
