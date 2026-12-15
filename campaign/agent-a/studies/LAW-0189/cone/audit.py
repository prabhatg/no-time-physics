from z3 import *
def check(name,f):
    s=SolverFor('QF_NRA')
    s.add(f)
    r=s.check()
    print(name,r);assert r==unsat
x,y,z,b,a,u,v,w=Reals('x y z b a u v w')
check('log concavity',And(3*b>=1,b<=1,12*b-36*b*b>0))
check('frequency denominator',And(a>1,b<=1,3*a*a-4*a*b**3+b**6<=0,b>=0))
check('mass monotonic',And(a>=1,b>=0,b<=1,4*a*b**3-2*b**6<0))
check('massless diagonal bound',And(3*b>=1,b<1,3-4*b**3+b**6<=-9*b*b+12*b-3))
check('thin optimum',And(y>0,2*(9*y*y+1)<12*y))
check('photon speed',And(x>=0,y>=0,z>=0,x+y+z>0,x*(2-x)+y*(2-y)+z*(2-z)>=2*(x+y+z)+(x+y+z)**2))
check('strict positive weight',And(x*x<=1,y*y<=1,z*z<=1,4*(a*x+b*y+u*z)**2>12*(a*a+b*b+u*u)))
check('frequency square root',And(x>=0,y>=0,z*z<=x*y,a*a-b*b==x-y,a*b==z,b*b>y))
check('Euclidean invisibility',And(y==x,z!=(x-y)**2,z==0))
check('rival fast branch',And(x>7/10,y>0,y*y==1+x*x*5/4,z>0,z*z==5/4,
      u>=0,u*u+x*x==1,z*u+x*12/z<=6*y,x<73/100))
check('moment cancellation',And(a*x+b*y==z,w*(a*x+b*y)-w*z!=0))
# Rational test for m=.1 independent of the numerical root isolation
F=151**2*(-9*b*b+12*b-3)
H=3*151**2-4*151*150*b**3+150**2*b**6
check('finite m upper speed .93807',And(3*b>=1,b<=1,10**10*F>=93807**2*H))
