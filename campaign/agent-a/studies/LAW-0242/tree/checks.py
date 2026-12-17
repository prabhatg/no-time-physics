import z3 as z
a,b,c,u,v,w,s,t,q,g,k,e=z.Reals('a b c u v w s t q g k e')
def check(label,*args,goal=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*args)
    assert solver.check()==goal
    print(label,goal)
check('reserve',q>=107000000,g<=5000000,k<=32000000000000,e>=-(10*g+k/1000000),q+e<25000000)
check('adverse correction possible outside budget',q==197800652,e<0,e+q<0,goal=z.sat)
check('stable shell endpoints',a>0,a*c-b*b>0,a*u*u-2*b*u*v+c*v*v<0)
check('unstable shell endpoints',a>0,a*c-b*b<0,a*b*b-2*b*b*a+c*a*a>=0)
check('time radial angular stable control',a>0,b>0,c>0,a*u*u+b*v*v+c*w*w<0)
check('no signal zero amplitude',s==0,q*s*s!=0)
