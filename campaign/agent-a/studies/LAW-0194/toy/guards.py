"""Each query asserts the negation of a local algebraic step."""
from z3 import *
def guard(name,hs,goal):
    q=SolverFor("QF_NRA")
    q.add(*hs,Not(goal))
    r=q.check()
    print(name,r)
    assert r==unsat
q,x,a,b,t,r,w=Reals('q x a b t r w')
guard("continuum threshold",
      [a>0,b>0,a*a==1+(q+1)**2,b*b==1+(q-1)**2,t>0,t*t==2],
      a+b>=2*t)
guard("continuum mean",
      [a>0,b>0,a*a+b*b==2*r*r,r>0],a+b<=2*r)
guard("radical increment",
      [x>=0,r>0,w>0,t>0,r*r==2+x,w*w==1+x,t*t==2],
      r-t<=w-1)
A,B,u,v,z=Reals('A B u v z')
guard('contact term',
      [u<=v,A<B,u+A>0,x*(u+A)==z,q*(v+B)==z,z>0],q<x)
m,E,D,F=Reals('m E D F')
guard('target penalty',
      [m>0,m<2,E>0,E*E==4+m*m,t>0,t*t==2,D==2*t-E,F>=2-m],
      And(D>0,F>t*D,10*F>11*D))
# A=1+r^2, x=P/2. h=sqrt(A), t=sqrt(A+x^2).
# q=r*t/h, w±=t±xr/h, S=2t.
h,y=Reals('h y')
guard('mass shell times h^2',
      [h*h==1+r*r,t*t==h*h+x*x],
      (h*t+x*r)**2 == h*h + (x*h+r*t)**2)
guard('both positive',
      [h>0,t>0,h*h==1+r*r,t*t==h*h+x*x],
      h*t>x*r)
guard('Jacobian times t*h^3',
      [h*h==1+r*r,t*t==h*h+x*x],
      And(t*t*h*h+r*r*h*h-r*r*t*t==h**4+x*x,
          (h*t+x*r)*(h*t-x*r)==h**4+x*x))
guard('forward fraction',
      [u>0,v>0,u>v,E>0,F>0,E*E==v+4,F*F==u+4,w*w==v,t*t==u,w>0,t>0],
      E*t>w*F)
guard('order sum and forward fraction',
      [a>0,b>0,t==a+b,E>0,t>E,
       u*(4*a*b*(t-E))==1,v*(4*a*b*(t+E))==1],
      And((u+v)*2*a*b*(t*t-E*E)==t,2*t*u==(t+E)*(u+v)))
# q >= 2, a*b>=q^2-1, s>=2q. s/(s^2-E^2) decreases.
s=Real('s')
guard('periodic tail monotone',
      [q>=2,s>=2*q,0<=E,E<=8],
      s*(4*q*q-E)<=2*q*(s*s-E))
guard('periodic tail bound',
      [q>=2],3*q**4<=2*(q*q-1)*(4*q*q-8))
d,g,c=Reals('d g c')
guard('rank one square row',
      [d*v==u],
      d*(x-g*c*v)**2==d*x*x-2*g*c*u*x+g*g*c*c*u*v)
guard('rank one square sum',
      [g*t==1],
      A-2*g*c*c+g*g*c*c*t==A-g*c*c)
guard('positive denominators strictly increase bubble',
      [s>q,q>E,E>=0],
      And(s-q<s-E,0<s*s-q*q,s*s-q*q<s*s-E*E))
