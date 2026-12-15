"""QF_NRA reductions. T is an externally supplied dressed separated threshold."""
from z3 import SolverFor,Reals,Or,unsat,sat
def check(title,*args,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*args)
    x=s.check()
    assert x==want
    print(title,x)

p,q,r,t,u,v,w=Reals('p q r t u v w')
check('positive root enclosure',p>=0,q>=0,(p*p-q*q)**2<=r**4,r>=0,(p-q)**2>r*r)
check('stable ladder gain',u>=0,u**8<1,Or(u>=1,1-u<=0))
check('Ward rank',2*p-1>q-20,r>=20,t<=q-r,t>=2*p-1)
check('projected eigenvector',q*q*u==0,q!=0,u!=0)
check('Wick selected atom below edge',p+q>=t,p+q<t)
# Unit mass, p=2, separated edge sqrt(8), common rest mass 3/2.
base=[t*t==8,t>0,4*u*u==25,u>0,2*v==2*t-1,w==t-u]
check('two admissible shifted lines',*base,w>0,v>0,v<t,want=sat)
check('both lines positive and subthreshold',*base,Or(v<=0,u<=0,t<=v,t<=u))
check('constant shift misses ten percent',*base,10*(t-v)<=11*w)
