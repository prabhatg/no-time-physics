from z3 import Reals,Solver,unsat,sat
a,b,c,d,p,q,x,y,z,s,t,u=Reals('a b c d p q x y z s t u')
def check(label,*args,want=unsat):
    solver=Solver();solver.set(timeout=3000);solver.add(*args);res=solver.check();print(label,res);assert res==want
check('threshold-lowered',x>y,y>=1,a>0,b>0,a*x+b*y>=(a+b)*x)
check('valence-not-sea',p>0,q>0,p!=q,x!=y,2*(p*x+q*y)==(p+q)*(x+y))
check('signed-negative',x>y,y>=1,z>=1,z<y,p>=0,p*(x-y)==z-y)
check('extra-low-pole',x>y,y>z,z>=1,p>0,q>0,p*(x-y)+q*(z-y)<0,want=sat)
check('filter-free',2*(a*x+b*y)-2*y*(a+b)!=2*a*(x-y))
check('four-branches',p>=0,x<=p,y<=p,z<=p,s<=p,x>=0,y>=0,z>=0,s>=0,(x+y)*(z+s)>4*p*p)
check('occupation-dilation',p>=0,p<=1,q>=0,q*q==1-p,q>1)
check('same-energy',x+y==a+b,t!=0,(x+y)*t!=(a+b)*t)
check('reference-clock',x+y==a+b,t!=0,(x-a)*t!=0,want=sat)
check('work',p>=q,x>=y,(p-q)*(x-y)<0)
check('survival',a>=0,b>=0,x*x==a*b,p>=0,t<=p,t>=0,z>=0,z<=1,2*x*z*t>p*(a+b))
check('both-tags',2*(s+u)+2*(s-u)+4*(a+b+c)!=4*(a+b+c+s))
check('gibbs',x>=0,x<=1,y>=0,y<=1,a>0,b>0,a*x+b*y>a+b)
check('gauss',p-q==0,p+1-(q+1)!=0)
