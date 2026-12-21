"""Exact real-arithmetic feasibility. Each gate is a separate statement."""
from z3 import *
count={"sat":0,"unsat":0}
def check(title,expected,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    s.set(timeout=15000)
    answer=s.check()
    print(title,answer)
    assert answer==expected
    count[str(answer)]+=1
x,y,t,a,b,c,d,r,u,v,p,q,w,s,g=Reals('x y t a b c d r u v p q w s g')
T=(65-63*x+15*x*x-x**3)/16
P=(x-1)*(x-3)*(x-7)*(x-9)
check('band extrema',unsat,x>=1,x<=9,T*T>1)
check('interpolation kernel',unsat,x>=1,x<=9,s>0,(s+1)*(s+9)*P**2>4096*(x+s)**2*(1-T*T))
check('equality forces transfer',unsat,65*r==16,(y-Q(189,640)*r)**2<=Q(1,1000)*(1-65*r/16),y!=Q(189,640)*r)
check('near equality allows both signs',sat,r==Q(241,1000),y>Q(189,640)*r,v<Q(189,640)*r,
    *[(z-Q(189,640)*r)**2<=Q(1,1000)*(1-65*r/16) for z in (v,y)])
check('depth-two bypass',unsat,r==Q(8,17),65*r<=16)
check('additional loss mimics homogeneous',unsat,s>0,g>1,
      ((5+s)*(5+g*s)-8)**2==((5+s)**2-8)**2)
# Two reciprocal probes. Noise and response use the SAME positive spectral residues.
# Coordinates in a toy model, no experimental bound used.
joint=[a*a+b*b==1,c*c+d*d==4,a*c+b*d==1,
       p==a*a/120+b*b/1680,q==c*c/120+d*d/1680,w==a*c/120+b*d/1680]
check('joint two-pole region',sat,*joint)
check('positive determinant with measured cross',unsat,*joint,p*q<=w*w)
check('one spectral direction excluded',unsat,*joint,a*d==b*c)
check('fixed determinant',unsat,*joint,p*q-w*w!=Q(3,120*1680))
check('static mixed sign plus',sat,*joint,a*c+b*d/4>0)
check('static mixed sign minus',sat,*joint,a*c+b*d/4<0)
check('static free contact',sat,*joint,u==a*c+b*d/4+g,v==a*c+b*d/4+s,u-v==100)
check('gravity slope changes',sat,p==1,q==2,p>0,q>0,x==1+p*t+t*t,y==1+q*t+t*t,t==-1,x!=y)
check('no slope fixed by discontinuity',sat,t>0,a==b,a+x*t==b+y*t+1,x!=y)
check('SJ positive part',unsat,x>=0,y>=0,x*y==0,x-y==t,x!=If(t>=0,t,0))
check('SJ positivity alone',sat,x>0,y>0,x-y==t,x!=If(t>=0,t,0))
check('same detector different field',sat,x>0,g>0,p>0,y==4*x,q==p/2,p*p*x==q*q*y,x!=y)
check('two-dimensional normalization independent of density',unsat,p>0,q>p,2*x==1,2*y==1,x!=y)
check('four-dimensional normalized scale',unsat,p>0,q==16*p,x>0,y>0,x*x==p,y*y==q,y!=4*x)
check('time only',sat,t==1,x==1,u==2*t,v==x,u!=t)
check('width only',sat,t==1,x==1,u==t,v==2*x,v!=x)
check('unknown intensity restores same count',sat,t>0,p>0,u==2*t,q>0,p*t**4==q*u**4,q!=p)
check('same-record calibrated metric',sat,p>0,t>0,x>0,t!=x,p*t**4==16,p*x**4==81,p==1)
check('separate ratio cannot drift with common density',unsat,t>0,x>0,p>0,p*t**4==16,p*x**4==81,3*t!=2*x)
check('load curvature',unsat,(a+x)*(b+y)-(a+x)*b-a*(b+y)+a*b!=x*y)
check('four grid redundancy',unsat,a*b*(a+x)*(b+y)!=a*(b+y)*(a+x)*b)
check('all-load hidden label alias',unsat,a>0,b>0,t>0,
      (t*a+1)*(t*b+1)!=t*t*(a+1/t)*(b+1/t))
check('alias implies false transfer',unsat,a>0,b>0,t>0,
      (t*a*b+a+b)*w== -1,w>=0)
print('totals',count["unsat"],'unsat',count["sat"],'sat')
