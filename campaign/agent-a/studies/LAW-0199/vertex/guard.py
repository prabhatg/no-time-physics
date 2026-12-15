from z3 import *
a,b,c,p,m,u,v,r,s,d,k,g,j,x,y=Reals('a b c p m u v r s d k g j x y')
def check(name,expected,*tests):
    z=SolverFor('QF_NRA')
    z.add(tests)
    ans=z.check()
    print(name,ans)
    assert ans==expected
P=1-r*r+2*r
M=1-r*r-2*r
D=1+r*r
check('R circle',unsat,P*P+M*M!=2*D*D)
check('all mixed terms matched',unsat,p*p+m*m==2,p+m==2,Or(p!=1,m!=1))
check('U source redefinition',unsat,p!=0,2*s==2*p*p,k*s==1,k*p*p!=1)
check('cross reduction',unsat,2*s==p*p+m*m,p!=m,s<=p*m)
check('R witness',sat,8*r==1,p*D==P,m*D==M,65*p==79,65*m==47,
      p*p+m*m==2,4225*p*m==3713,p*m<9*RealVal('.1'))
check('exchange average',unsat,p*p+m*m==2,2*a==p+m,
      2*b==1+p*m,a*a!=b)
# Exact tests of two finite-range calibrations. Degree-one response factors.
def norm(t):return (1+t*a)**2+(1+t*b)**2
check('affine factors identified',unsat,norm(1)==2,norm(2)==2,Or(a!=0,b!=0))
check('one point can hide',sat,norm(1)==2,a==RealVal('0.4'),b==RealVal('-0.8'),
      (1+a)*(1+b)==RealVal('0.28'))
# Mixed response of a single reflection pair and the static curvature
check('mixed ward',unsat,y*y-x*x==a+b,(a+b)!=(y-x)*(y+x))
check('Landau difference',unsat,(x+y)*(x**3+y**3)-4*x*x*y*y!=
      (x-y)**2*(x*x+3*x*y+y*y))
check('positive difference',unsat,x>0,y>0,x!=y,
      (x+y)*(x**3+y**3)<=4*x*x*y*y)
# A longitudinal-transverse mixing of strength c in the common block
# (a,c;c,b) modifies the Schur complement only off axis.
check('screened response',unsat,a>0,a*b>c*c,c!=0,p+m==2*u,
      p*p+m*m==2,p!=m,b-u*u*c*c/a<=b-c*c/a)
check('one percent mixed bounds exchange',unsat,p*p+m*m==2,p+m>=RealVal('1.98'),
      p*m<=RealVal('.96'))
check('three percent survives',sat,p*p+m*m==2,p+m==RealVal('1.98'),
      p*m==RealVal('.9602'),p>m)
