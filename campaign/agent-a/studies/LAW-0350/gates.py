"""Finite consistency and calibrated rivals. Each SAT model is substituted."""
from z3 import *
stats={'sat':0,'unsat':0}
def check(name,expect,*f):
    s=Solver();s.set(timeout=15000);s.add(*f)
    r=s.check();print(name,str(r).upper())
    assert r==expect
    stats[str(r)]+=1
    if r==sat:
        m=s.model()
        assert all(is_true(m.eval(t,model_completion=True)) for t in f)
h,g,r,e,v,xi,lam,m,b,c,d=Reals('H G rho e v xi Lambda m B C D')
p={(i,j):Bool('pre%d%d'%(i,j)) for i in range(4) for j in range(4)}
order=[Not(p[i,i]) for i in range(4)]+[Implies(And(p[i,j],p[j,k]),p[i,k]) for i in range(4) for j in range(4) for k in range(4)]
edges=[p[0,1],p[0,2],p[1,3],p[2,3],Not(p[1,2]),Not(p[2,1])]
a=Real('GramWeight')
# W=(1-a)I+a11^T is positive for these parameters, independent of precedence.
patch=[h>0,g>0,r>0,e==1,v>=0,6*xi==1,lam==3*h*h,m==0,
       b==h*h+3*v,c==5*h*h+10*v,d==14*h*h+21*v,0<a,a<1]
check('four-event-patch-interface',sat,*order,*edges,*patch,h==1,v==Q(1,8))
check('cycle',unsat,*order,*edges,p[3,0])
check('trace-mismatch',unsat,*patch,5*d!=21*c-35*b)
check('inferred-H',unsat,*patch,3*c-10*b!=5*h*h)
check('patch-density-free',sat,*patch,r==16,g==1,a==Q(1,3))
check('conformal-vs-half',unsat,*patch,2*xi==1)
check('no-mass-from-order',sat,*order,*edges,m==2)
x,y,z,t=Reals('x y z t')
check('noncommon-switch-exact-alias',sat,x==1,v==1,t==Q(1,20),b==x+3*v,c==5*x+10*(v+t),
      d==14*x+21*(v+2*t),5*d==21*c-35*b,3*c-10*b!=5*x)
check('positive-bath-current-deficit',unsat,x>0,5*x/3+10*v>=5*x+10*v)
check('free-geometry-scale',sat,x>0,y>0,x!=y,r==16,z==1,r*x**4==z*y**4)
check('zero-tensor-mass',unsat,x>0,3*x*x-(3*x)**2/3<0)
check('opposite-U1',sat,x==1,y==-1,x+y==0,x*x==y*y)
check('positive-cuts',unsat,x>0,y>0,10*y*y*x*x/30!=x*y*y*x/3)
check('coefficient-step',unsat,x>=0,(x+2)*(x+3)*(x+7)>=(x+3)*(x+4)*(x+5))
check('first-minor',unsat,x>=0,y>x,(Q(2,10)-Q(1,10))*(y-x)<=0)
check('two-zones',unsat,x>0,y>0,z>0,t>0,Or(100*z<97*x,100*t>103*y),x==z,y==t)
check('flat-triangle',sat,x==1,y==Q(1,2),z>0,y**2+z**2==1,(x-y)**2+z**2==1)
check('fourth-flat-receiver',unsat,x==1,y==Q(1,2),z>0,y*y+z*z==1,
      t*t+m*m==1,(t-x)**2+m*m==1,(t-y)**2+(m-z)**2==1)
f=[x,y,z,t]
num=7*sum(f)**2-25*sum(i*i for i in f)
# Necessary flat condition from the six-event bordered determinant.
check('signed-calibration-rival',sat,x==2,y==1,z==1,t==1,num==0)
def value(a):return 7*(a+y+z+t)**2-25*(a*a+y*y+z*z+t*t)
check('calibration-concave',unsat, value(1+x)!=(1-x)*value(1)+x*value(2)+18*x*(1-x))
check('calibration-corners',unsat,*[Or(i==1,i==2) for i in f],num<=0,sum(f)!=5)
check('calibration-interior',unsat,x>0,x<1,y>=0,z>=0,(1-x)*y+x*z+18*x*(1-x)<=0)
k=Int('triality')
check('three-quark-center',unsat,(3*k)%3!=0)
check('meson-center',unsat,(k-k)%3!=0)
check('fundamental-center',sat,k==1,k%3!=0)
check('constant-vacuum',unsat,lam!=x,lam-x==0)
print('totals',stats['unsat'],'UNSAT',stats['sat'],'SAT')
