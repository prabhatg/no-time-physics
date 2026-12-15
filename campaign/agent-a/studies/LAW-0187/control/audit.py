from z3 import *
def check(name,bad):
    s=SolverFor('QF_NRA');s.add(bad)
    answer=s.check();print(name,answer);assert answer==unsat
x,y,z,a,b,c,t,u,w,e,L=Reals('x y z a b c t u w e L')
check('curl Ward',x*(y*c-z*b)+y*(z*a-x*c)+z*(x*b-y*a)!=0)
check('coercive form',4*x*x+9*y*y-8*x*y<5*y*y)
check('ledger',y*(a*b-w*x)+w*x*y+a*x*c-a*(y*b+x*c)!=0)
check('spectral port',And(w>=-1,w<=1,x*x+y*y+2*w*x*y<0))
check('light gap',And(a<=1,b<=1,t<2,t>=4-a-b))
check('signed band',And(0<u,u<2,x>=0,x<=2,-1/(4*u)+x*x/64>=0))
check('Gaussian work',And(0<z,z<=1/20,0<e,e<=1,0<u,u<2,
    (6*z*z+4*z**4)*e*u>=4*z+4*z**3))
check('pulse interval',And(0<=t,t<=34./1024,7*t>1/4))
check('cross factor',And(0<=L,L<=2048,0<=t,t<=34./1024,
    7-8*9*L*t**4/15<6))
check('pulse sign',And(0<=x,x<=2,30<=y,y<=34,9*x*x>=6*y*y))
