import z3 as z
x,y,u,v,w,t,b,r,n,j=z.Reals('x y u v w t b r n j')
def check(name,*eq,goal=z.unsat):
    s=z.SolverFor('QF_NRA');s.add(*eq)
    status=s.check()
    print(name,status)
    assert status==goal
a=x+y+u
s=a-3*(x*y+x*u+y*u)/16
bounds=[x>=0,x<=4,y>=0,y<=4,u>=0,u<=4]
check('symbol lower',*bounds,4*s<a)
check('symbol upper',*bounds,s>a)
check('symbol saturation',*bounds,a>0,4*s==a,goal=z.sat)
check('stiffness inertia speed',j>0,n>0,8*x==j*n,2*j*y==n,4*x!=j*j*y)
check('Gauss endpoint',v+w==u,(v+t)+(w-t)!=u)
check('closed variation',n>=1, 4*n*x==u, u==0,x!=0)
check('mean occupation failure',4*x==1-2,x>=0)
check('nonzero unitarity',u>0,x<=1,x>=0,x==1,x+u<=1)
check('battery loss equality',u==x-2*b*y+b*b, v==x-y*y, u!=v+(y-b)**2)
check('battery unique minimum',u>0,v>=0,b!=y,u*(v+(b-y)**2)<=u*v)
check('stored-work ambiguity',x==3,(1+5)==2*x,(2+4)==2*x,r==(1+25)/2-x*x,t==(4+16)/2-x*x,r!=t,goal=z.sat)
check('dressing preserves constraint',x==4*n*y,x*u-4*n*y*u!=0)
