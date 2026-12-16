from gravity import *
from z3 import Reals,SolverFor,unsat
x,y,u,v=Reals('x y u v')
def prove(*args):
 z=SolverFor('QF_NRA');z.add(*args)
 assert z.check()==unsat
prove(x>=0,x<=1/2,x*x>1/4)
prove((x*x-u)**2!=x**4-2*u*x*x+u*u)
prove(u>=.64,v<=.02,v>=u*u)
prove(x>0, (1+x)-4*(1+4*x)+3*(1+x)*(1+4*x)!=12*x*x)
print('Z3 threshold, variance, contradiction and paired pole algebra OK')
u,v=a[0]/B,a[2]/B
assert u>A('.64') and v<A('.02') and v<u*u
print('R2 R4 minimumR4',ticks(u),ticks(v),ticks(u*u))
t=1/u.sqrt()
f=lambda k: 12*k**4/((t+k*k)*(t+4*k*k))
k=root(f,A(1)/20)
print('pole mass, negative slope magnitude, lower crossover, in Planck units',*[ticks(z) for z in [t.sqrt(),1/t,k,k/M]])
print('zero slope-free-parameter actual single wave 1% crossing in Planck units',ticks((t/99).sqrt()/M))
