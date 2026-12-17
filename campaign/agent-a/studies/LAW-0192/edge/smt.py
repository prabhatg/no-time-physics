from z3 import *
x,y,n,r,t,z,w,v,a,b,c,h=Reals('x y n r t z w v a b c h')
def check(label,*args,wanted=unsat):
    s=SolverFor('QF_NRA')
    s.add(*args)
    out=s.check()
    print(label,out)
    assert out==wanted
A=lambda n: 4*n+8*n*n
B=lambda n: 1+8*n+8*n*n
check('ratio start',22*B(2)>27*A(2))
check('rational square',n>=2,A(n)**2*(n+1)>n*B(n)**2)
check('supersolution',n>=2, ((4*n+6)*A(n)-(n+1)*B(n))*B(n+1)>3*(n+2)*A(n)*A(n+1))
check('monotone recurrence',n>=1,x>0,y>=x,((4*n+2)*x-n)*y>((4*n+2)*y-n)*x)
check('cosh series step',n>=1,6*(n+1)>(2*n+2)*(2*n+1))
check('tail mass',n>=2,n*(n-1)>n*n)
check('disk conditional kernel',x>=0,y>=0,x+y<1,1-x-y>(1-x)*(1-y))
check('off-center spectator',2*x*y>x*x+y*y)
check('massless split',x>=y,y>=0,x-y<=v,x*x>2*x*y+v*v)
check('lag endpoint',a>0,b>a,t>=a,t<=b,x>=0,x*t<=4,x*a>4)
check('derivative changes sign only upward',x>0,b>=a,x*a>=4,x*b<4)
check('cut through splitting',h>0,x>=0,x<=h,4*h*h+x*x>(9*h/4)**2)
check('hidden energy below 1.9 mu',RealVal(3)**10*4**19<=RealVal(5)**10*3**19)
check('same threshold dark mode',x==RealVal(3)/4,y==x*x,z==RealVal(3)/5,y<z,z<1,
      w==0, y+w*z==y+w*y, y+z>y+y,wanted=sat)
check('conditional covariance',x*x<=t*t,y*y<=t*t,t>=0,x*y>t*t)
check('rms lower bound',x>=0,x*x<=t*t,t>=0,x>t)
check('flat comparison switch',x>=0,y>=0,z>=0,t>=0,x<=y+z,t<=y+z,x*t>(y+z)**2)
check('positive transfer contraction',x>=0,x<=1,y>=0,y<=1,t>=0,z>=0,x*x*t+y*y*z>t+z)
