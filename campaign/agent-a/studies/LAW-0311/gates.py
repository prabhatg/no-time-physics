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
check('cost',unsat,a>0,b>0,w*w<=4*a*b,4*a*b*r==w*w,Or(r<0,r>1))
check('silent',sat,a==1,b==1,w==0,4*a*b*r==w*w,r==0)
check('saturate',unsat,a>0,b==a,w==2*a,w*w!=4*a*b)
check('projection',unsat,a==b+c,c>=0,b>a)
check('helstrom',unsat,s>=0,s<=1,r==1-s*s,2*(1-s)<r)
check('advantage',unsat,p>=0,1-r==4*p*p,1-r<=4*a,p*p>a)
check('root',unsat,z>=1,(z*z+1+z)**2+1!=(z*z+2+2*z)*(z*z+1))
check('hidden',unsat,z>=1,r*(z*z+1+z)*(z+2)==z*z+2+2*z,Or(9*z*r<1,z*r>5))
check('host',sat,z==16,r*(z*z+1+z)*(z+2)==z*z+2+2*z,r<Q(3,50))
check('normal',unsat,x*x+y*y+z*z==1,z*z==1,5*(x+z)**2>=3*(3*x*x+2*x*z+2*z*z+2*y*y))
def common(r):
    return [x*x+y*y+z*z>0,z*z>=r*(x*x+y*y+z*z),5*(x+z)**2>=3*r*(3*x*x+2*x*z+2*z*z+2*y*y)]
check('blindmax',unsat,*common(Q(9569,10000)))
check('blindmin',sat,*common(Q(9568,10000)),x==Q(2123,10000),y==0,z==1)
check('adapt',sat,x==Q(1,2),z==1,y==0,5*(x+z)**2==3*(3*x*x+2*x*z+2*z*z+2*y*y))
check('cut',unsat,t>=0,u>=x,x>=0,u>=y,y>=0,a<=t*x*y,a>t*u*u)
check('weyl',unsat,(4*x*(64*x**3))**3!=(64*x**3)**4)
check('tie',sat,p==64,a>0,5*a*a==1,a>Q(44,100))
check('frob',unsat,p>0,2*p*t*t<=v,x*x<=1,2*p*(x*t)**2>v)
check('slope',unsat,t>=b,x<=6*(t-b),If(x>0,x,0)>6*(t-b))
check('compact',unsat,p>=3,Or(p-1<=0,4*p-5<=0))
check('phase',unsat,x*x+y*y==1,(a+b*x)**2+(b*y)**2!=a*a+b*b+2*a*b*x)
check('twoarms',unsat,a*b!=0,a*a+b*b+2*a*b*x==a*a+b*b+2*a*b*y,x!=y)
check('conjugate',sat,x==0,y==1,z==-1,x*x+y*y==1,x*x+z*z==1)
check('coefficient',unsat,d<0,t>0,c>0,-24*t*t*d+27*t**3*c<=0)
check('inverse',unsat,d<0,t>0,b*t**3==a*a-d*t,b<=0)
check('overlap',unsat,x>=0,x<y,y<1,(1-x)**3*(1+x)<=(1-y)**3*(1+y))
check('thinning',unsat,p>0,q>0,y*p*q==p*x,y*q!=x)
check('loss',sat,x>0,x**4==Q(1,16),x==Q(1,2))
check('selective',sat,x==Q(135,256),y*(2-x)==x,y<x)
# Scale coordinates by 1000. Boundary strictness is irrelevant on the continuous law.
A,B,P,Q,R,Y=Reals('A B P Q R Y')
def box(v,m):return And(v>=m-2,v<=m+2)
check('stripguards',unsat,box(A,2000),box(B,4000),box(P,1980),box(Q,3000),box(R,3980),
 Or(A-P>=40,B-R>=40,A<=P,B<=R,R-A<=1000,Q<=A,Q>=R))
check('vertical',unsat,box(A,4000),box(B,2000),box(P,4250),box(Q,5000),box(R,4500),
 Or(B>=A,A>=P,P>=R,R>=Q,Q>=6000))
check('void',unsat,x>=0,y>=0,u>=v,v>=0,d>=1,
 x*u+y*v+d*(u-v)<(x+y)*v+(1+x)*(u-v))
check('screen',unsat,p>0,q>0,u>v,r*(p+q)==p*u+q*v,Or(r<=v,r>=u))
check('mixture',unsat,x>0,x<1,u!=v,x*(1-x)*(u-v)**2<=0)
check('iid',unsat,u>0,x>0,y>0,x*y*u==0)
check('frame',unsat,a>b,b>=0,(a+b)*x==q,(a-b)*w==q*x,(a*a-b*b)*w!=q*q)
check('decay',unsat,a>b,b>=0,(a-b)*w==q*s,-(1-w)*a*x-w*b*y!= -a*((1-w)*x+w*y)+q*s*y)
check('cluster',unsat,x>=0,y>=0,1-(1-x)*(1-y)>x+y)
check('plateau',sat,a==2,b==0,100*q==1,w*(a*a-b*b)==q*q,w>0,w<1)
