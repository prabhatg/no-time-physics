from z3 import And,Or,Reals,SolverFor,sat,unsat
import sympy as sp

def check(name,premises,result=unsat):
    s=SolverFor('QF_NRA')
    s.add(*premises)
    out=s.check()
    assert out==result
    print(name,out)

v,t,d,h,x,y,r,s=Reals('v t d h x y r s')
# Positive orthogonal cell lengths x transverse, y longitudinal, s = y/x.
check('phase and charge current invariant',
      [v>0,h>0,x>0,y>0,t>0,r*h==v,
       Or(r*(h*t)!=v*t,r**3*(h*x)**2*(h*y)!=v**3*x*x*y)])
check('flux and angular ratio identify transverse material length',
      [v>0,r>0,x>0,y>0,h>0,d>0,
       v*x==h,h**3*s==v**3*x*x*y,s*x==y,d**3*s==v**3*x*x*y,d!=h])
check('flux alone misses shape',
      [v==1,x==1,y==1,h==2,d>0,v**3*x*x*y==v**3*h*h*d],sat)
check('known pressure forbids dilation',
      [v>0,h>0,r>0,r*h==v,r**4==v**4,h!=1])

# Uniform-phi displacement L in proper time. D denotes its time derivative.
F,U,xi,Du,Dx,A,n,T,L,D=Reals('F U xi Du Dx A n T L D')
Q=F*xi-F*(U+xi)-A+(Du+Dx)/n
Q2=F*(xi-L)-F*(U+xi-L)-(A-D/n)+(Du+Dx-D)/n
check('uniform phase ruler time gauge',[n>0,Q2!=Q])
check('ADM material length identity',[n>0,Q!=-F*U+((Du+Dx)/n-A)])

# For a single scalar mode, a is leaf scale, k is comoving.
a,k,W,S,B=Reals('a k W S B')
check('conditional Ricci cancellation',
      [a>0,k>0,B!=0,2*k*k*S==-B*a*a,B+2*k*k*S/(a*a)!=0])
check('compensating conformal Hessian exists',
      [a==1,k==1,B*100000==1,2*k*k*S==-B*a*a,S!=0],sat)

# Exact separate examples, field phi=eta. Proper intervals evaluated by integration.
u=sp.symbols('u',real=True)
bump=1+sp.sin(sp.pi*u)**2/50
factor=sp.integrate(bump,(u,0,1))
assert factor==sp.Rational(101,100)
assert bump.subs(u,0)==bump.subs(u,1)==1
print('proper time, proper length, phase span, material ruler')
print('temporal perturbation',factor,1,1,1)
print('spatial perturbation',1,factor,1,1)
