import z3 as Z
a,b,c,d,g,h,j,n,r,s,t,u,x,y=Z.Reals('a b c d g h j n r s t u x y')
def check(label,*p,expected=Z.unsat):
    k=Z.SolverFor('QF_NRA')
    k.set(timeout=4000)
    k.add(*p);z=k.check()
    print(label,z)
    assert z==expected
check('split reference integrability',a>0,h>0,r>=0,r<=1,
    d*d==(a+2*r*h)*(a+2*r*h+4*h),d>0,d<=r*h)
check('gap',a>0,h>0,d>0,d*d==a*(a+4*h),x*(a+2*h+d)==2*h,
      Z.Or(x<=0,x>=1))
check('Gram',n>1,x*x+y*y>0,n*(x*x+y*y)+2*x*y<=0)
check('Wilson lag',x>0,y>0,a>=0,b>=0,(x+y)*(x*a*a+y*b*b)<(x*a+y*b)**2)
check('cap',10*x>=9,11*x<=9)
check('complementary',0<=x,x<=4,0<=y,y<=4,
    Z.Or(4*(x+y)-x*y>16,4*(x+y)-x*y<0))
check('stagger',x==4,y==4,4*(x+y)-x*y!=16)
check('growth',t>0,u>=0,t>=4*u,-t*t+2*t*u+u*u>=0)
check('imaginary argument',x>0,y>0,x*y==1,x+y<2)
check('single pole fit failure',a>0,b>0,a<b,x>0,y>0,
     (x+y)*(x*a*a+y*b*b)==(x*a+y*b)**2)
check('multi pole',a>0,b>0,a<b,x>0,y>0,2*(x*a+y*b)==x+y,expected=Z.sat)
