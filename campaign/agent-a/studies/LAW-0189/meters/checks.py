from z3 import *
def check(label,status,*terms):
    solver=SolverFor('QF_NRA')
    solver.add(*terms)
    result=solver.check()
    print(label,result)
    assert result==status
a,b,c,e,s,u,v,x,y,z=Reals('a b c e s u v x y z')
check('beat-condition',unsat,a*a-b*b==u*u-v*v,(a-b)*(a+b)!=(u-v)*(u+v))
check('derivative-sign',unsat,c*c-s*s==1,s>e,e>0,s*s+(c+2)*c-(1+2*c)-2*e*s<=0)
check('strict-defect',unsat,a>b,b>0,u>v,v>0,a*a-u*u>b*b-v*v,(a-b)*(a+b)<=(u-v)*(u+v))
check('mixed-calibration',sat,e>0,v>0,a>0,e*e-a*a==v*v,e*e-e*e==0)
check('noise',unsat,x<=a,y<=a,z<=a,u>=-a,v>=-a,b>=-a,x+y+z-u-v-b>6*a)
check('shear',sat,a==Q(1,2),1-a*a>0,2+2*a==3,2-2*a==1)
check('dual',unsat,z*(x-y)+z*(y-x)!=0)
check('multiplicative-map',unsat,a>0,b>0,c>0,a*b*c==1,b*c!=1/a)
