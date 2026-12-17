from z3 import Reals,SolverFor,unsat
x,y,t,d=Reals('x y t d')
s=SolverFor('QF_NRA')
s.add(x>0,y>0,0<d,d<1,t>=0,t*t==x*y,(t*d)**2>=x*y)
assert s.check()==unsat
print('phase damping rival unsat')
from flint import arb as A,ctx
ctx.prec=180
def out(label,*v):print(label,*[x.str(11) for x in v])
center=(A('7990.9')+A('7.0401'))/2
u=(A('1.7')+A('.0007'))/2
band=center+A(0,u)
calc=(A('7985.2493','.0001')+A('7.038864','.000001'))/2
assert calc.upper()<band.lower()
out('center per us, width sum/2 band, e-fold time ps, band in ps',center,band,10**6/center,10**6/band)
out('matched per us, Ps contrast after one central e-fold: central, input band, matched, equal extra dephasing',calc,A(-1).exp(),(-band/center).exp(),(-calc/center).exp(),A(-2).exp())
