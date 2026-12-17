from z3 import Reals,SolverFor,Or,And,unsat,sat

def check(label,*args,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*args)
    r=s.check()
    print(label,r)
    assert r==want

# A+B-K2-Q=2d, sqrt(AB)=k sqrt(Q)-d.
a,b,k,q,x,d,z=Reals('a b k q x d z')
check('rationalization',x*x==q,z*z==a*b,z==k*x-d,
      2*k*d*x!=k*k*q+d*d-a*b)
check('norm permutation',a+b==k+q,a*b==k*q,
      Or(And(a!=k,a!=q),And(b!=k,b!=q),And(a==k,b!=q),And(a==q,b!=k)))
# Axes in integer-norm count. A bound from first shell only.
u,v,y=Reals('u v y')
check('bridge',u<=.260054,v>=.670597,y==v-u,y<.410543)
# Galerkin cut with finite signed detuning
w,e,p2=Reals('w e p2')
check('pair veto',w>=0,e>=0,z>=0,z<=e+w,z*z>=4+p2,e*e-p2+2*w*e+w*w<4)
g,h,t=Reals('g h t')
check('quartet envelope',h==d*x,t*t+h*h==4*g*g*(1-x*x)**2,
      t*t!=4*g*g*(1-x*x)**2-d*d*x*x)
check('opposite initial slope',x==0,h==0,g==1,
      t*t+h*h==4*g*g*(1-x*x)**2,t<0,want=sat)
