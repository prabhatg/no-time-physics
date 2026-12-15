from z3 import *
from itertools import combinations
def check(name,*qs,expect=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*qs)
    ans=s.check()
    assert ans==expect,(name,ans)
    print(name,ans)
a,b,c,d,e,f,g,h,k,q,r,t,x,y,z=Reals('a b c d e f g h k q r t x y z')
check('zero column exception',a==0,b==1,a*b==b*a,a*x!=b,expect=sat)
check('real pivot',a*a+b*b>0,b*c==a*d,(a*a+b*b)*c!=a*(a*c+b*d))
check('angular disconnected',a*a+b*b>0,a==-a,b==-b)
check('hitting bound',a>=0,b>=0,c>=0,d>=0,a*b<=c*d,t>=0,t*d<1,t*d<=x*(1-t*d),t*a*b>x*c*(1-t*d))
check('one hit ratio',t>=0,t<1,q>=0,q<=1,t<=d*(1-t),d>=0,q*(1-t)*(1+d)<q*(1-t*q))
check('incidence',a>=0,b>=0,c>=0,d>=0,x>=0,x<=Q(1,50),2*b<=5*x*a,3*c<=4*x*b,4*d<=3*x*c,b+c+d>3*x*a)
check('site replacement',x>=0,q>=0,q<=1,a>=0,b>=0,c>=0,q>=a+4*x,c<=3*x*b,(a*b+c)*(1+x)>q*b)
check('row sum',r>=0,c>=0,c<1,z>=0,(1-c)*z<=r,r>0,z>r/(1-c))
check('recoil normalization',a>0,b>0,a==2*b*b,c==b*b,a!=2*c)
check('meter',a==2*b*b,a==2*c*c,b>=0,c>=0,b!=c)
check('ratio rank',a<0,b>0,c<0,d<0,a*d-b*c<=0)
check('noise determinant',a>=0,b>=0,c>=0,d>=0,x*x+y*y<=a*b,z*z+t*t<=c*d,(x*t-y*z)**2>a*b*c*d)
u=[Bool(str(i)) for i in range(18)]
s=Solver()
for i,j in combinations(range(len(u)),2):
    if j//2>i//2+1:s.add(Or(Not(u[i]),Not(u[j])))
s.add(PbGe([(i,1) for i in u],5))
assert s.check()==unsat
print('five hits on nonadjacent walks',s.check())
