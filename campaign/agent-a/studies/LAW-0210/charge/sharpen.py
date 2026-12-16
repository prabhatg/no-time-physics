from z3 import SolverFor,Reals,unsat
a,b,t,g,Q=Reals('a b t g Q')
def chk(name,*args):
 z=SolverFor("QF_NRA");z.add(*args);assert z.check()==unsat;print(name,'unsat')
chk('Bernoulli beta cube',b>=0,b<=1,b**3<1-3*(1-b*b)/2)
chk('timelike endpoint',g>0,Q>0,a>=0,a<=Q,t>=Q+12/g,b*b*t==t-a,b>=0,2*b/t>g*b**3/6)
chk('spacelike endpoint',g>0,Q>0,a>=0,a<=Q,t>=Q+12/g,b*b*t==t-a,b>=0,2*b/(t+Q)>g*b**3/6)
chk('spacelike lower endpoint',g>0,Q>0,g*Q<1,a>=0,t>=a,t<=12/g-Q,b*b*t==t-a,b>=0,t>0,2*b/(t+Q)<g*b**3/6)
chk('timelike lower endpoint',g>0,Q>0,g*Q<1,a>=0,t>=a,t<=12/g,b*b*t==t-a,b>=0,t>0,2*b/t<g*b**3/6)
