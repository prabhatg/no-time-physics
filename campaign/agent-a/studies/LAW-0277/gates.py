import z3 as z
a,x,y,q,r,u,b,j,d,v,p,t,g,h,n,s,w=z.Reals('a x y q r u b j d v p t g h n s w')
def check(label,*conds,want=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*conds)
    result=solver.check()
    print(label,result)
    assert result==want
classes=z.Or(z.And(x>=0,x<=1,u>=4,4*q==6*(1-x)+x*u-4),
             q>=z.Q(1,2),10**105*p<=22000*13,z.And(a>0,j>=0,a*d==-j))
check('union',classes,q<0,d>0,p*10**100>=3)
check('unclassified-U',z.Not(classes),x==0,q==-1,p==1,d==1,want=z.sat)
check('opposite-transfers',a>0,b>0,a**3*x==b**3*y,x<0,y>0)
check('stellar-rescale',r>1,t>0,g>0,x>0,y>=x,g*t*t*x==g*(t*r)**2*y)
check('dust-cancels',a>0,b>0,x>0,y>0,x*b==a,y*b*g==a*g,g>0,x!=y)
check('cold-vs-stability',r*8>=1,w>=1,25*q>=280*r*w,4*x>=1091**2,u==q*x,100*u<=4+3*u)
check('unstable-cold',h==0,g>0,q==0,u==q*x,x>=1091**2,100*u<=4+3*u,want=z.sat)
check('threshold',q>=0,w>=1,w*w==1+q,r==z.Q(1,8),25*q==280*r*w,want=z.sat)
# Broken branch potential reduced to X, compare to the tangent of the symmetric minimum.
# Y=X*/Xc>1, hXc^2=4B/Y², x=X/Xc<=1.
check('mixed-phase',y>1,x>0,x<=1,2*y*(y-1)*x-(y*y-1)*x*x<=0)
check('reversible',s*g!=0,x>0,h>0,j*g*s*x>0,d*g*s*x<0,want=z.sat)
