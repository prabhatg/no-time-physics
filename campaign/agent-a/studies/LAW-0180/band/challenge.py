import numpy as np
import z3 as z
G=np.ones(4)/2
O=np.array([0,1,0,-1])/np.sqrt(2.)
H=2*np.eye(4)-np.roll(np.eye(4),1,axis=0)-np.roll(np.eye(4),-1,axis=0)
for a,b in [(np.eye(4)[0],-5/16),(.5*G+np.sqrt(.75)*O,-3/8)]:
    assert abs(G@a-.5)<1e-12 and abs(a@a-1)<1e-12
    for s in (.01,.001,.0001):
        y=sum(np.linalg.eigvalsh(H+sign*2*s*np.outer(a,a))[0] for sign in (1,-1))/(2*s**2)
        print(s,'curvature %.7f'%y)
        if s==.001: assert abs(y-b)<1e-5
def check(label,expect,*tests):
    sol=z.SolverFor('QF_NRA')
    sol.add(*tests)
    assert sol.check()==expect
    print(label,expect)
x,y,a,b,c,d,v,u=z.Reals('x y a b c d v u')
check('rank-one equation',z.unsat,x*x==2,x**3-u*x*x-4*x+2*u==0)
check('monotonicity',z.unsat,y*y-2*y+8<=0)
check('diagonal maximum',z.unsat,(a+b+c)**2>3*(a*a+b*b+c*c))
check('middle derivative',z.unsat,8*v==2*2*2,v<=.5)
check('orientation pair',z.unsat,2*x*x-1==-1,x!=0)
check('trace zero',z.unsat,x!=0,2*x==0)
check('no SU3 anticommutator',z.unsat,d==1,d==-d)
check('center phase',z.sat,2*a==-1,4*b*b==3,b>0,a*a+b*b==1,a*a*a-3*a*b*b==1)
check('odd phase zero',z.sat,a==b,a>0,a<1,c==0,(a-b)**2+c*c==0)
check('even phase zero forbidden',z.unsat,a==b,a>0, a*a+b*b+c*c==0)
check('new curvature',z.unsat,4*a==1,4*b==3,c==-4*a*b/2,c==-5/16)
check('matched projection',z.sat,4*a==1,4*b==3,c==-4*a*b/2,c==-3/8)
