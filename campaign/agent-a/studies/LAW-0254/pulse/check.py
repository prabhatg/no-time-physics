import z3 as z
p,a,x,r,k,g,c,d,l,t=z.Reals('p a x r k g c d l t')
def test(name,want,*args):
 s=z.SolverFor('QF_NRA');s.add(*args)
 assert s.check()==want
 print(name,want)
 if want==z.sat: print(s.model())
test('kick',z.unsat,p>0,x>0,k>0,g>=0,p*r-a*x>=0,-k*k*p*x-g*(p*r-a*x)>=0)
test('uniform',z.unsat,p*r-a*x==0,k==0,-k*k*p*x-g*(p*r-a*x)!=0)
test('reverse',z.sat,k>0,p*x<0,p*r-a*x==0,-k*k*p*x-g*(p*r-a*x)>0)
test('local',z.unsat,l>0,l<=z.RealVal('3.89e-12'),d>=z.RealVal('2.8e-8'),d<=7000*l)
test('squeeze',z.sat,c*d==1,c>0,c<1,c*z.RealVal('2.81e-8')<z.RealVal('3.88e-12'),d<30000)
test('equal_cost',z.unsat,c*d==1,c>0,c<1,c*c+d*d<=2)
