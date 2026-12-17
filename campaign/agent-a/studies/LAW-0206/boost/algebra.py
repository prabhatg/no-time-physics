from z3 import *
def no(name,*args):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==unsat
 print(name,'unsat')
k,w,m,x,y,z,p,q=Reals('k w m x y z p q')
no('massive current',k>0,w==k+m*m-x*x,w>0,
 1/k-(m*m/k+z)/w!=(1-x*x/k-z)/w)
no('sylvester',x>0,y>0,(x+y)*p==z,(x+y)*q==z,p!=q)
no('equal shell',x==y,z!=p,p==z+(x-y)*q)
no('negative virtual band',x>0,y>0,x*x==1+p*p+z*z,y*y==1+q*q+z*z,(x+y)**2<=(p-q)**2+1)
no('canonical rotation',x*x+y*y==1,(x*p-y*q)**2+(y*p+x*q)**2!=p*p+q*q)
# Scalar differential-operator symbols. Partial derivatives of H on a mass eigenstate.
no('KH',x>0,x*y==p,x*y-p!=0)
no('KK vector field',x>0,x*y==p,x*z==q,x*(y*k-z*w)!=p*k-q*w)
no('symmetrized divergence',x>0,x*y==p,x*z==q,k==w,x*k+y*z!=x*w+z*y)
