from z3 import *
def ask(title,*bad):
 s=SolverFor('QF_NRA')
 s.set(timeout=12000)
 s.add(*bad)
 a=s.check()
 print(title,a)
 assert a==unsat
x,y,z,h,r,c,k,b,M,E,d,p,q,t,v,u=Reals('x y z h r c k b M E d p q t v u')
ask('compact plaquette',x*x+y*y==1,z*z+h*h==1,(x-z)**2+(y-h)**2!=2-2*(x*z+y*h))
ask('derivative commutator product',k>=0,c>=0,h>=0,b>=k*h,M>=k*b,M<k*k*h)
ask('heat gap coefficient',24*(4*p/2/16/3)!=p)
ask('integrated coefficient',5*p/128!=15*p/16/24)
ask('electric denominator',x>0,y>0,M>=x,M>=y,2*x*y*(x+y)**3>16*M**5)
ask('electric response',p>0,r>0,t>0,(p+t)*x==p*r,r<=x)
ask('stress homogeneous bounds',x>0,y>0,z>0,x<=y,z*z==y,2*z*t==x,Or(t<=0,2*t>z))
ask('point strain total',x>0,y==0,c>0,
    Or(x-c*(y-x)==x,x-c*(y-x)+y-c*(x-y)!=x+y))
ask('gauge torque',x*y-z*h==p,h*z-y*x==q,p+q!=0)
ask('third derivative neutral jet',k>0,x*y>0,u>0,p==t-3*h*x,
    q==t-3*h*x+u*k*x*y,q<=p)
ask('flat baseline no first links',c==0,r==c*c,r>0)
