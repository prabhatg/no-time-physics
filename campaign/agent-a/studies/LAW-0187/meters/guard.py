from z3 import *
def check(name, expected, *conditions):
    q=SolverFor("QF_NRA");q.add(*conditions)
    status=q.check()
    print(name,status)
    assert status==expected
x,p,q,g,c,h,u,v,d,r,s=Reals('x p q g c h u v d r s')
check('thermal lower kernel',unsat,0<x,x<1,x+x**4-x**2-x**3<=0)
check('thermal upper kernel',unsat,0<x,x<1,x+x**4-x**2-x**3>x*(1-x)*(1-x**5))
check('paired conditional excess',unsat,p>0,g>0,c>0,h>0,(p*g**2+c*h)**2 <= p**2*g**4)
check('reflection cancellation',unsat,g*(p-q)+g*(q-p)!=0)
check('nonequilibrium foil',sat,p>q,q>0,g>h,h>0,g*(p-q)+h*(q-p)>0)
A=u*u-r;B=v*v-s
check('conformal polynomial',unsat,
      r*B**2+s*A**2-2*d*A*B-(u*B-v*A)**2!=A*B*(r+s-2*d-(u-v)**2))
check('positive conformal denominator',unsat,x>=0,x<=1,r>=0,r<=x*x,(1+x)**2-r<=0)
check('opposite marks change length',sat, u==1+Q(1,4),r==Q(1,64),128*A==99*2)
check('hidden shear SPD changing diagonal',sat,1-p*p>0,p==Q(1,2),2+2*p==3,2-2*p==1)
