from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=20000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    # SMT parser expands let binders. Names of printer-generated temporaries are immaterial.
    old=parse_smt2_string(f.read_text())
    new=parse_smt2_string(s.to_smt2())
    assert len(old)==len(new) and all(eq(x,y) for x,y in zip(old,new)),name
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in [*args,*old])
        witness=f.with_suffix('.model')
        if '--write' in sys.argv:
            vs=sorted(z3util.get_vars(And(*args)),key=str)
            witness.write_text(''.join(f'(define-fun {z} () {z.sort()} {m.eval(z).sexpr()})\n' for z in vs))
        # Replace declarations by archived ground definitions, including algebraic roots.
        ground=witness.read_text()+'\n'.join(z for z in f.read_text().splitlines() if not z.startswith('(declare-fun'))
        terms=parse_smt2_string(ground)
        assert len(terms)==len(old) and all(is_true(simplify(t)) for t in terms),name
a,b,c,d,e,f,x,y,z,r,s,t,u,v,p,q=Reals('a b c d e f x y z r s t u v p q')
check('bell',unsat,5*x==6,4*y==5,x==y)
check('retry',unsat,147*x==20,59613*y==8168,x==y)
check('stop',unsat,a>0,b>0,c>0,a/b*b/c!=a/c)
check('spectator',sat,5*x==4,6*y==5,x!=y,3*x*y==2)
check('preflag',unsat,a==b,c==d,x==y,(a-2*x*c)/2!=(b-2*y*d)/2)
check('conditioning',sat,5*x==4,6*y==5,x!=y,x*y==Q(2,3),5*z==4,z==x)
check('shock',unsat,a>0,5*b==1,a*b<=0)
check('splitter',unsat,r>0,s>0,s*(r/2)**2<=r*b,4*b<r*s)
check('readout',sat,p==Q(1,4),q==Q(1,2),x==Q(1,2),y==Q(3,8),z==1,
    (y-x)*p**2+(z-x)*p**3==0,(1-q)*((y-x)*q**2+(z-x)*q**3)==Q(1,64))
check('energy',unsat,b>=0,(b+b*b)/(1+b)!=b)
check('gaussian',unsat,x>0,y>=0,1/x*(1/(1/x+y))!=1/(1+x*y))
check('minor',unsat,d>0,b>0,d>=b,1/d>1/b)
check('pairMean',unsat,a>0,x==Q(4,5),(a+x*a)/2!=Q(9,10)*a)
check('bounds',unsat,z>0,u>0,u<=1,Or(4*(4+z)<4*(4+z*u),4>4+z*u))
check('ward',unsat,e*r**2*x-r*(e*r*x)!=0)
check('line',sat,a==0,b==Q(1,10),x==1+12*a*a,y==1+12*b*b,y>x)
check('contact',sat,a==0,b==1,x==1,y==x+8*b,x!=y)
check('massiveClock',unsat,a>0,b>0,x>0,y>0,r>0,r*r*a*a==r*r*b*b,a*a*y*y==b*b*x*x,Or(a!=b,x!=y))
check('masslessClock',sat,a==2,b==4,x==3,y==6,a*y==b*x,a!=b)
check('Wonly',sat,a==2,b==3,x==3,y==2,a*x==b*y,a*y!=b*x)
check('WR',unsat,a>0,b>0,x>0,y>0,a*x==b*y,a*y==b*x,Or(a!=b,x!=y))
check('unstamped',sat,a==1,b==2,x==2,y==1,a*x==b*y,a!=b)
check('directed',unsat,a<0,b!=0,(a*x*x+b*x*y+a*y*y)!=(a*x*x+(b/2)*x*y+(b/2)*y*x+a*y*y))
check('weyl',unsat,c>0,a>b,c/6*(2*a)-c/6*(2*b)<=0)
