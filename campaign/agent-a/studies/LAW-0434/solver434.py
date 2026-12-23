"""Exact real constraints. UNSAT rules out a negation. SAT is an intended control."""
from z3 import *
counts={"sat":0,"unsat":0}
def check(name,*constraints,want=unsat):
    s=SolverFor("QF_NRA");s.set(timeout=10000)
    s.add(*constraints);ans=s.check()
    print(name,ans)
    assert ans==want,(name,ans)
    counts[str(ans)]+=1
a,b,c,d,n,R,x,y,p,q,v,w=Reals('a b c d n R x y p q v w')
check('nonexpansion step',x*x+y*y<=a*a+b*b,2*(a*(x-a)+b*(y-b))+(x-a)**2+(y-b)**2>0)
check('initial', (0-1)*(0*a*b-b*b)!=b*b)
def cost(n):return (n-1)*(n*a*b-b*b)
check('increment',cost(n+1)!=cost(n)+2*n*a*b-b*b)
check('projected pair',2*x<=a,2*y<=b,2*(x+y)>a+b)
check('uniform cost',n>=2, a>=0,b>=0,d>=0,a<=d,b<=d,n*a*b-b*b>(n-1)*d*d)
check('sublinear bound',n>0,d>0,v>=n*d,2*v<=n*d)
check('finite to limit',a>0,b>=0,R*a==b+1,R*a<=b)
check('path norm',x<=y,y<=v,v<=x,v!=x)
check('reciprocal slopes',a>=-1,a<=1,b>=-1,b<=1,a*b==1,a*a!=1)
check('one way gain',a>0,a<1,a*a<1,want=sat)
check('rotation twice',a==-1,a*a==1,a!=1,want=sat)
check('cycle products',x!=0,x*a==1,x*b==1,a!=b)
check('cycle offsets',a+b!=0,a==1,b==1,want=sat)
check('semibound shift',x>=a,x+c<a+c)
check('Lorentz axis',a+2*b+c==0,a-2*b+c==0,Or(b!=0,a+c!=0))
check('two cone test',a>0,b>0,a<=b,b<=a,a!=b)
check('unequal native cones',a==1,b==2,x==1,2*y==3,y>a*x,y<b*x,want=sat)
check('partial swap',a*a+b*b==1,b*b==1,a!=0)
check('nonorthogonal pure tags',x>0,x<=1,y>=0,y<=1,x*x*y*y==x*x,y!=1)
check('exact lag degeneracy',v+d*a!=(v-d*b)+d*(a+b))
check('loss mimic',a==Q(99,100),b==Q(999,1000),x==a*b,x!=a,want=sat)
for k in [1,2,8,32,128]:
    # trajectory along positive outer branch until last step
    check('outer range '+str(k),n>=0,n<=k,2*k+2-n/2<1)
print('UNSAT',counts["unsat"],'SAT',counts["sat"])
