from z3 import Reals,SolverFor,unsat
def reject(name,*cs):
    s=SolverFor('QF_NRA');s.add(*cs)
    assert s.check()==unsat
    print(name,'unsat')
x,y,z,a,b,t=Reals('x y z a b t')
reject('maximum hopping',x>=0,1000*x>=1367,4*x*x*x-6*x<=2)
reject('singlet',x>=2,a>=0,10000*x*x*a<=1,40000*a>1)
reject('two-copy cap',1000*x>=633,1000*y>=633,a>=0,10000*(x*x+y*y)*a<=1,8000*a>=1)
reject('auxiliary detuning',x>0,1000*x<=1,y>=2,y<=6,z==x**3-x*x/1000-(y*y+256)*x+y*y/1000,
       z==0,10000*x>=9)
reject('commutator',a==x*y+z,b==x*y,a-b!=z)
