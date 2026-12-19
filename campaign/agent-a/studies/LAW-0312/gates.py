from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=10000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    else:assert f.read_text()==s.to_smt2()
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in args)
        print('witness',name,*sorted(str(k)+'='+str(m[k]) for k in m if not k.arity()))
a,b,c,d,k,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d k p q r s t u v w x y z')
for n in [4,5,6]:
    links=Ints(' '.join('e'+str(i) for i in range(n)))
    phase=sum(links[:2])-sum(links[2:])
    for j in range(n):
        new=[(e+int(i==j))%3 for i,e in enumerate(links)]
        change=sum(new[:2])-sum(new[2:])-phase
        check(f'center{n}_{j}',unsat,*[And(e>=0,e<3) for e in links],
              Or(change%3!=(1 if j<2 else 2),3*new[j]%3!=3*links[j]%3),logic='QF_LIA')
check('twists',unsat,a*b<0,b*c<0,c*a<0)
check('twoTwists',sat,a*b<0,b*c<0,c*a>0)
check('boundOriginal',sat,6*x==1,173*x**3-172*x**4<1)
for name,L,H in [('four',3*x**4-2*x**3,259*x**3-258*x**4),('three',3*y*y-2*x*x,43*x*x-42*y*y)]:
    domain=[x>=0,x<=1,y*y<=x**3]
    check(name+'low',unsat,*domain,Or(L>1,And(3*x<=2,L>0)))
    check(name+'high',unsat,*domain,Or(H<0,And(6*x>=1,H<1)))
    check(name+'sharp',sat,*domain,6*x==1,H==1)
check('triangle',unsat,a>=1,a<=b+c,2*b<1,2*c<1)
check('gap',unsat,a<=b+c,a>=p,b<=q,c<=r,p>q+r)
check('compensate',unsat,d>0,0<x,x<1,2*(1-d*(1-x))>=2-d*(1-x*x))
check('slope',unsat,b+d==1,b>=0,d>=Q(95,100),b>Q(1,20))
check('match',sat,b+d==1,b==Q(1,40),d>=Q(95,100),b+Q(5,2)*d>=Q(19,8))
check('scalarSplit',unsat,a>0,8*b==a,6*c==a,4*b!=3*c)
check('matched',unsat,a>0,b==a,r==2*a,4*a*b*k==r*r,k!=1)
check('zeroAccess',sat,a==b,b>0,r==0,4*a*b*k==r*r,k==0)
check('durationLoss',sat,x>0,x**4==Q(1,16),y==1,x!=y)
check('distanceLoss',unsat,x>=0,x<=1,(1-x)**3*(1+x)==Q(135,377),4*x<=1)
check('metricTwin',sat,a==1,b==2,x==a**4,y==b**4/16,x==y)
i,j,l,N=Ints('i j l N')
check('oddOctet',unsat,Distinct(i,j,l),*[And(u>=0,u<=2,(N-u)%2==0) for u in [i,j,l]],logic='QF_LIA')
check('angleProduct',unsat,a>=0,b>=0,c>=0,a+b+c==3,a*b*c>1)
# 3x3 triangular Leibniz minor and squared magnitude of an odd winding
def det(u,v,w,x,y,z,a,b,c):
    return u*(y*c-z*b)-v*(x*c-z*a)+w*(x*b-y*a)
check('triangular',unsat,det(d,0,0,x,d,0,y,z,d)!=d**3)
check('signOdd',unsat,a>0,b>0,x*x+y*y==1,
      Or(a*a+4*b*b*y*y!=a*a+4*b*b*(1-x*x),And(x!=0,a*a+4*b*b*y*y>=a*a+4*b*b)))
