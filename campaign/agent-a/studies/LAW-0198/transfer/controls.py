from z3 import *
def check(name,args,expect=unsat):
    s=SolverFor("QF_NRA")
    s.add(*args)
    status=s.check()
    print(name,status)
    assert status==expect
    if expect==sat:print(' witness',sorted((str(x),str(s.model()[x])) for x in s.model().decls()))
print('Z3',get_version_string())
x,y,c,z,u,v=Reals('x y c z u v')
check('Ward',[x>0,y>0, ((y*y-x*x)*y+(x*x-y*y)*x)*(x+y)!=(y*y-x*x)**2])
check('induced cone',[z>0, u>0, 99<=100*c,100*c<=101,u*z*c*c==0])
check('bare isotropic positive revival within 1%', [z==1,u==100, (z+u)*c*c==u, 99<=100*c, c<=1],sat)
check('positive spectral residual',[c>0,x>0,y>0,v>0,z*(x+y)*((x+y)**2+v)==2*c*v,z<=0])
# Real coordinates normalized so O_j=|q_j|²/2.
# Compute remote response jet to the kick pi_j -> pi_j - kick q_j
# with arbitrary initial velocities and Kdot. q_j=(r,s), q_i=(x,y),
# K_ij = u+iv. Terms independent of pi_j may be arbitrary.
r,s,dx,dy,m,n,ax,ay,J,H,U,V,t=Reals('r s dx dy m n ax ay J H U V t')
def third(kick):
    f=m-kick*r
    g=n-kick*s
    jx=J-u*f+v*g-U*r+V*s
    jy=H-v*f-u*g-V*r-U*s
    return 3*(dx*ax+dy*ay)+x*jx+y*jy
contraction=x*(u*r-v*s)+y*(v*r+u*s)
check('third derivative jet',[third(t)-third(0)!=t*contraction])
check('flat aligned nonzero',[u>0,v==0,x==r,x>0,y==0,s==0,t>0,third(t)<=third(0)])
check('zero distant matrix element',[u==0,v==0,third(t)!=third(0)])
check('release alignment',[u>0,x*x+y*y==1,r*r+s*s==1,v==0,t==1,third(t)==third(0),
                           x==1,y==0,s==1],sat)
# Supplementary analytic control. x=cos(p), y=3(2+cosh a).
d=(x+2)**2*((y-2*(x+2))**2-(x+2)**2)
check('slope subluminal away from massless origin',
      [-1<=x,x<=1,y>=9,Or(y>9,x<1),d<=y**2*(1-x**2)])
check('massless polynomial remainder',
      [(x+2)**2*(7-x)-27*(1+x)!=(1-x)**3])
