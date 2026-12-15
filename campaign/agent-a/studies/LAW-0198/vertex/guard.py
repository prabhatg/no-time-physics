"""Independent real-algebra constraints and small stencil rival search."""
from z3 import *
def check(name,want,*phi):
    s=Solver();s.set(timeout=5000);s.add(*phi)
    r=s.check()
    print(name,r)
    assert r==want
u,v,x,y,c,d,a,b,t,z,w=Reals('u v x y c d a b t z w')
check('rotated endpoint determinant',unsat,c*c+d*d==1,
      (u+c*c*u+d*d*v)*(v+c*c*v+d*d*u)-c*c*d*d*(u-v)**2!=4*u*v+d*d*(u-v)**2)
check('increasing for unequal modes',unsat,u>0,v>0,u!=v,x<y,
      4*u*v+x*(u-v)**2>=4*u*v+y*(u-v)**2)
check('charge Ward on both signs',unsat,u>0,v>0,w>0,w*w==4*u*v,
      w*x==u+v,w*y==u-v,Or(x*(u-v)*w!=u*u-v*v,y*(u+v)*w!=u*u-v*v))
# Include both xy and xz plaquettes. Unit b derivative, with z sign profile amplitudes h.
for j,h,expected in [(0,0,0),(1,2,-2),(2,1,-1)]:
    check('linear alternating wave '+str(j),unsat,
          32*x==4*(4+h),y==1-2*x,4*y!=expected)
    check('wrong doubled forecast '+str(j),unsat,32*x==4*(4+h),2==1-2*x)
def p(k):return a+b*k+c*k*k+d*k*k*k
check('planar alias',sat,d==0,c==0,p(-4)==0,p(-8)==1)
check('degree one resolved',unsat,d==0,c==0,p(-4)==0,p(-8)==0,Or(a!=0,b!=0))
check('nonplanar alias',sat,d==0,p(-4)==0,p(-8)==0,p(0)==1)
check('unique normalized quadratic',unsat,d==0,p(-4)==0,p(-8)==0,p(0)==1,
      Or(32*c!=1,32*b!=12,p(-6)*8!=-1))
check('degree two resolved',unsat,d==0,p(-4)==0,p(-8)==0,p(-6)==0,Or(a!=0,b!=0,c!=0))
check('cubic alias',sat,p(-4)==0,p(-8)==0,p(-6)==0,p(0)==1)
check('failed 1/8 control',sat,p(-4)==0,p(-8)==0,p(-6)==0,
      p(0)==1,8*p(-2)!=1)
check('corrected cubic coefficient',unsat,p(-4)==0,p(-8)==0,p(-6)==0,p(0)==1,4*p(-2)!=1)
# Phase sign and a compact winding cannot be inferred from a single sin² reading.
check('reflected phase alias',sat,x*x+y*y==1,x>0,y>0,z== -x,z*z==x*x)
# Analytical fourth-field follow-up, b factored out of the input.
xx=[1,1,-1,-1]; yy=[0,-2,0,2]
assert [2*xx[i]+yy[i]-yy[i-1] for i in range(4)]==[0]*4
assert [-2*yy[i]-xx[(i+1)%4]+xx[i] for i in range(4)]==[0,6,0,-6]
assert [xx[i-1]+xx[(i+1)%4]-2*xx[i] for i in range(4)]==[-2*j for j in xx]
check('fourth wave phase change',unsat,x>0,x*x==2,2*b>0,b>3/8,
      32*t==32*b-(x/2)*(1+x/2),Or(t<=0,t>=b))
