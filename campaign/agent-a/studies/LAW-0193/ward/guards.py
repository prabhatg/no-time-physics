from z3 import *
def reject(name,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==unsat
    print(name,'unsat')
a,b,c,d,u,v,w,r,s,x,y,z,m,t=Reals('a b c d u v w r s x y z m t')
reject('rank-one inverse',a>0,a==1-u,v*a==1,v-1-u*v!=0)
reject('resolved gradient', (a+u-v)+(b+w-u)-(c+x-v)-(d+w-x)!=a+b-c-d)
reject('mixed contact',-(a-b)**2!=-a*a-b*b+2*a*b)
reject('log curvature',a>0,b>0,a*x==b,a*y==-d+x*c,a*b*z==c*b-a*d,y!=z*x)
reject('linear calibration',w==a*d-b*c,w>0,r*w==d*u-b*v,s*w==a*v-c*u,
       (a*r+b*s-u)**2+(c*r+d*s-v)**2>0)
reject('flat fixed response',a>0,2*a==1,8*b==1,2*a*c==2*b,4*c!=1)
reject('balanced charge',2*(u+1)!=(2*u+1)+1)
reject('balanced pair',(u+1)**2-(2*u+1)!=u*u)
reject('neutral match',m>0,u>0,a>0,b>0,a==u*u*m*b,
       x+4*a+(2*u+1)*m*b!=x+3*a+(u+1)**2*m*b)
reject('variance floor',z>0,z<8,z*v>=(1+x*x*2)/8,64*v<=1)
reject('shift invariance',t*t+(-t)*(-t)-2*t*t!=0)
