from z3 import *
def prove(label,*query):
 s=SolverFor('QF_NRA')
 s.add(*query)
 assert s.check()==unsat
 print(label,'unsat')
x,y,u,v,w,z,f,g,h,k,a,b=Reals('x y u v w z f g h k a b')
prove('contact cancellation',x>0,y>0,(x**3+y**3)*(x+y)-4*x*x*y*y!=(x-y)**2*((x+y)**2+x*y))
prove('magnetic sign',x>0,y>0,x!=y,(x*x-y*y)**2*((x+y)**2+x*y)<=0)
prove('small q weight',x>0,y==x,4*x*x*u==v**2,
      v**2*((x+y)**2+x*y)!=5*u*4*x**4)
prove('positive derivative',x>y,y>=0,w>0,x<=z,w*x*(z-y)<=w*y*(z-x),z>0)
prove('disk Hessian',k>0,h>=0,100*h<=k,100*g<99*f,f>0,g>0,
      a*k==h, (1-a)*f<=g)
prove('pole sign',k>0,g>0,k*g<=0)
prove('common speed variance condition',k>0,h>0,k*v==5*a,h*v==5*b,k*b!=h*a)
prove('disjoint speed gates',u>=0,v>=0,Or(u<99/100,v>103/100),u>=99/100,u<=101/100,v<=u*101/100)
