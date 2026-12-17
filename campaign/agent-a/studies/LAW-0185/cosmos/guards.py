from z3 import *
def check(tag,*a,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*a)
    r=s.check()
    print(tag,r)
    assert r==expect
m,h,u,w,v,f,p,q,r,t,z,a,b,x=Reals('m h u w v f p q r t z a b x')
check('monotone derivative numerator',m>0,h>0,u>0,w<0,v>0,f>0,
      -h*(u-2*f*w+v*f*f)-(m-h*f)*(v*f-w)>=0)
check('contrast positive variance',u>0,v>0,u*v>w*w,u-2*f*w+v*f*f<=0)
check('left of split',p>=416,p*p<=168200)
check('right of split',p<=-42,q<=-149,r<=-371,t<=-106,p*p+q*q+r*r+t*t<=168200)
check('matter conservation with true varying vacuum',m>0,h>0,p+3*h*m==0,p+3*h*m+q==0,q!=0)
check('exchange fixes exponent',h>0,m>0,3*h*h==m+a*h*h,2*q*h*h==m,2*q!=3-a)
check('constant fraction Friedmann dust',a<3,(3-a)*p==m,(3-a)*q==m*f*f*f,p*f*f*f!=q)
check('sign symmetric one-sigma rival variance',x>=0,x<=1,z>=0,z*z+x*x==1,
      2*x*x+2*z*z!=2)
check('walk covariance',p>=0,q>=p,q>0,(p+(q-p))!=q)
check('density factor',m*x==v,m*24==3,3*x!=24*v)
check('common vacuum shift remains free',p+q==z,r+t==z,q!=t,expect=sat)
check('matched positive matter',m>0,h>0,3*h*h==m+a*h*h,a==RealVal('2.055'),expect=sat)
