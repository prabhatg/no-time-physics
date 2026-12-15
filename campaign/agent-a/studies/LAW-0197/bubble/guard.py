from z3 import *
def no(name, *args):
 s=SolverFor('QF_NRA')
 s.set(timeout=5000)
 s.add(*args)
 z=s.check()
 assert z==unsat,(name,z)
 print(name,z)
S,p,a,b,T,E,q,t,d,x,y,z,v=Reals('S p a b T E q t d x y z v')
A=(S+p*t)/2
B=(S-p*t)/2
Q=S*t/2
w=1-t*t
shell=(S*S-p*p)*w==4
no('shell plus',shell,A*A!=1+(p/2+Q)**2)
no('shell minus',shell,B*B!=1+(p/2-Q)**2)
no('Jacobian',w>0,shell,S*d*w*w==4*t, (S+t*d)*S*w!=4*A*B)
no('inverse common variable',a*a==1+(p/2+q)**2,b*b==1+(p/2-q)**2,
   (a-b)*(a+b)!=2*p*q)
no('both orderings',S==a+b,a>0,b>0,S>E,E>0,
   1/(4*a*b*(S-E))+1/(4*a*b*(S+E))!=S/(2*a*b*(S*S-E*E)))
no('invariant denominator',shell,(S*S-E*E)*w!=4-(E*E-p*p)*w)
no('positive at fixed s',x<4,0<w,w<=1,4-x*w<=0)
no('strict backward difference',x>0,y>0,z>=0,v>=0,x<y,z<v,
   x*(x+z)>=y*(y+v))
no('threshold regularity',S>0,E>0,w>0,S>E,
   (1-E/S)/(2*(S*S-E*E)*w)!=1/(2*w*S*(S+E)))
no('tail product',q>=8,p>=0,p<=4,x>=q+p/2,y>=q-p/2,4*x*y<3*q*q)
no('tail bound',q>=8,S>=2*q,x*4>=3*q*q,E>0,E<5,
   S*q**3>2*x*(S*S-E*E))
no('collective failure',x>1,y>1,z>0,v>0,d==(x-1)*v,y+2*d/z<=1)
no('momentum at fixed mass',x*x==4+p*p,y*y==4*(1-t*t)+p*p,
   (x-y)*(x+y)!=4*t*t)
no('constant backward weight is identified',x>y,v+(z-1)*x==v+(z-1)*y,z!=1)
no('momentum counterterm defeats identification',d==x-y,v-y-d!=v-x)
