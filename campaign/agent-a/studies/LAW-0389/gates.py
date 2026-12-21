"""Real algebra obligations only. No transcendental replacement inside Z3."""
from z3 import *
def check(label,want,*rules):
    solver=SolverFor('QF_NRA')
    solver.add(*rules)
    got=solver.check()
    print(label,got,sorted((k.name(),str(solver.model()[k])) for k in solver.model()) if got==sat else [])
    assert got==want
a,b,x,y,u,v,t,l,h,p,q,r=Reals('a b x y u v t l h p q r')
check('positive averaging',unsat,a>=0,b>=0,a+b==1,l<=x,l<=y,x<=h,y<=h,Or(a*x+b*y<l,a*x+b*y>h))
check('signed contrast reverses',sat,x==2,y==3,l==1,h==1,x>=l,y>=h,x-y<l-h)
check('nuisance orthogonal projection',sat,x==2,y==3,l==1,h==1,t==(x+y)/2,x-t<l-(l+h)/2)
check('variance kills mean-mass torque floor',unsat,a*b>0,a+b==1,x>y,a*x*x+b*y*y<=(a*x+b*y)**2)
g=(1-y*y)*(1+y/2);den=(1+2*y)**2
check('tail lower',unsat,y>=0,7*y<=4,g<(1-7*y/4)**2*den)
check('tail upper',unsat,0<=y,y<=1,g>(1-7*y/4+7*y*y/2)**2*den)
check('upper after support',unsat,y>=1,1-7*y/4+7*y*y/2<=0)
check('two branch rates under one flux prior',sat,b==4,a>0,a*a*b==1,p==2,q>0,q*q*p==1,a!=q)
check('branch normalization',unsat,a>0,b>1,a*a*b==1,(1-a*a)*x==a*a,x*(b-1)!=1)
check('source count',unsat,x*x<=t*y,y>0,b>0,t<b,x*x>=b*y)
check('decimation',unsat,0<a,a<1,a*a==a)
check('Kron reduction',unsat,(1+a*a)*p==a*(x+y),(1+a*a)*((p-a*x)**2+(y-a*p)**2)!=(y-a*a*x)**2)
check('recoil mismatch',unsat,x>y,y>0,t>=0,t<(x-y)**2,(x+y)*((x-y)**2-t)<=0)
check('allowed threshold',sat,x==12,y==10,t==4,2*y*u==x*x-y*y-t,2*x*u==x*x-y*y+t)
check('positive cut',unsat,x>0,y>0,l>0,x*y*l<0)
check('finite map growth',unsat,b>0,h>0,x>0,t>0,b*x>=6*t,h*b*x>=3,y>=h*(b*x*x-2*t*x),y<2*x)
check('contraction',unsat,r>=0,r<1,x>=0,y>=0,x<=r*x+y,(1-r)*x>y)
check('identical observable odds',unsat,x==y,x>0,a==b,a>0,t*b*y==a*x,t!=1)
check('transport sign loss',sat,x==1,y==-1,x*y!=1)
