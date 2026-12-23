"""Real arithmetic only. Frame with propagation along the third axis."""
from z3 import *
def check(label,r,*args,show=()):
    s=Solver()
    s.set(timeout=12000)
    s.add(*args)
    result=s.check()
    print(label,result,*(s.model().eval(x) for x in show if result==sat))
    assert result==r
x,y,z,b,c,d,a,w,t,h,k=Reals('x y z b c d a w t h k')
tt=[z==0,b==0,c==0,x+y+z==0] # entries xx yy zz xz yz xy
check('kernel-at-given-shears',unsat,*tt,x-y==0,d==0,Or(x!=0,y!=0,z!=0,b!=0,c!=0,d!=0))
for i,j in [(1,0),(0,1)]:
    check('free-shear',sat,*tt,x==i,d==j,show=[x,y,z,b,c,d])
check('all-screens',unsat,x+y==0,x+z==0,y+z==0,
      y+z+x==0,(x+y)/2+d==0,(x+z)/2+b==0,(y+z)/2+c==0,
      Or(x!=0,y!=0,z!=0,b!=0,c!=0,d!=0))
check('global-sum-rival',sat,x==1,y==0,x+y+z==0,x+y!=0,show=[x,y,z])
check('isotropy',unsat,3*a+6*b==1,a+b==3*b/2,Or(15*a!=1,15*b!=2))
check('screen-alpha',unsat,2-4*a==0,2*a!=1)
check('fixed-total-alpha',unsat,2-4*a==Q(2,3),3*a!=1)
check('static-normalization',unsat,2*a==1,k*(1-a)==8,k!=16)
check('scalar-share',unsat,3*a==1,(1-a)*y==a,2*w==1-y,4*w!=1)
check('positive-scalars',unsat,a>Q(1,2),2-4*a>=0)
check('gamma-cut',unsat,4*w==1,Abs((1-2*w)-Q(1000021,1000000))<=Q(115,1000000))
check('pole-splitting',unsat,h>0,x>0,y>0,x*x-y*y==0,2*x*y==h,x!=y)
check('unstable-endpoint',unsat,t>Q(3,2),-4+2*(1+t)<=0)
check('stable-repair',unsat,t>Q(3,2),t<Q(8,5),2*(1+t)/4>=4)
check('power-margin',unsat,Abs(x)<=Q(1,100),Or(Q(1777,10000)+x<=Q(1099,10000)+Q(5,100),Q(421,10000)+x>=Q(1099,10000)-Q(5,100)))
# Two positive relaxation strengths, rates 0.002 and 0.05, at Ω=0.01.
def loss(r,f):return Q(f*r,r*r+f*f)
def gain(r,f):return Q(f*f,r*r+f*f)
cs=[x>0,y>0,gain(2,10)*x+gain(50,10)*y==Q(833325,10**7),
              loss(2,10)*x+loss(50,10)*y==Q(864530,10**7)]
check('two-pole-match',sat,*cs,loss(2,160)*x+loss(50,160)*y<Q(11,100),show=[x,y])
