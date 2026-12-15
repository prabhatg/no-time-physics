"""Real polynomial reductions. Every command negates the proposed implication."""
from z3 import SolverFor,Reals,unsat
assert __debug__
j,x,y,t,s,r,n,w,u,v,a,h,q,z=Reals('j x y t s r n w u v a h q z')
def guard(name,*bad):
    solver=SolverFor("QF_NRA")
    solver.add(*bad)
    result=solver.check()
    print(name,result)
    assert result==unsat
A=lambda k:8*k*k+4*k
B=lambda k:8*k*k+8*k+1
guard('central start',22*B(2)>27*A(2))
guard('central increasing',j>=2,y>=x,x>0,((4*j+6)*x-(j+1))*y>((4*j+6)*y-(j+1))*x)
guard('central envelope',j>=2,((4*j+6)*A(j)-(j+1)*B(j))*B(j+1) > (3*j+6)*A(j)*A(j+1))
guard('central square',j>=2,A(j)**2*(j+1)>j*B(j)**2)
guard('telescoping tail',j>=2,(j-1)*j>j*j)
guard('tilt return loss',x>=0,y>=0,y<=1,3*((x+2)/3)*y - 3*y > x-1,x>=1)
guard('fourth moment via IBP',n>=1,v>=w,u>=0,2*n*v+u<=2+3*n/10000,20000*n*w>20000+3*n)
guard('rank one hit',t>=0,t<1,100*t<=1-t,x>=0,y>=0,x<=t*y,100*x>(1-t)*y)
guard('Fourier by parts',a>=0,s>=0,s<=1,h>=1,h*x<=a*s,x>a)
guard('alternating base',a>=0,a<=1,t>=0,2*t*t>=1+a,1+a>2*t)
guard('alternating pair',2*t*t>=1+a,2*(1+a)>(2*t)**2)
guard('positive denominator',x>0,q>=0,q<=1,x<1-q,1-q-x<=0)
guard('geometric induction',r>=0,r<1,w>=0,z>=0,z*(1-r)<=w,(w+r*z)*(1-r)>w)
guard('sinh terms',j>=7,(j+1)*(j+2)<72)
guard('c squared monotonicity',x>=0,x<=y,x+3*x*x/20000>y+3*y*y/20000)
guard('moment monotonicity',x>=1,y>=x,(20000+3*y)*x>(20000+3*x)*y)
guard('log series telescope',j>=2,2*j*j*(j-1)**2>(2*j-1)*j**3)
guard('mass correction sign',x>0,z>=0,x*(x+2*z)>(x+z)**2)
