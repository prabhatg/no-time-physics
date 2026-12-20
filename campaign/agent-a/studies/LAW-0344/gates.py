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
x,y,z,u,v,w,a,b,c,d,e,m,n,h,t,r,s=Reals("x y z u v w a b c d e m n h t r s")
p=Real('p')
check('passive',unsat,x*y-z*z>=Q(1,4),s>0,x>0,y>0,x*s*s+y<s)
check('pure',unsat,x*y-z*z>=Q(1,4),s>0,x>0,y>0,x*s*s+y==s,Or(2*s*x!=1,z!=0))
check('hot',sat,x*y-z*z>=Q(1,4),s==1,x==y,x>1,z==0)
check('squeeze',sat,x*y-z*z==Q(1,4),x==Q(1,200),y>10,z==0)
check('symplectic',unsat,a*(2-a*b)*b-(a*b-1)*(1-a*b)!=1)
check('unprepared',sat,a>0,b>0,a*b!=1,(a*b-1)**2>1)
check('stable',unsat,c*c<1,s>0,s*s==1-c*c,s*s*(c*x+y)**2+(-s*s*x+c*y)**2!=s*s*x*x+y*y)
check('unstable',sat,c< -1,x< -1,x*x-2*c*x+1==0)
check('different',sat,a>0,b>0,a+b==1,x>0,y<0,a*x+b*y==0,a*x*x+b*y*y>0)
check('closure',unsat,a>0,b>0,a+b==1,x!=y,a*x*x+b*y*y==(a*x+b*y)**2)
check('prediction',unsat,b>0,2*c*b==x,y==2*c*x-b,y!=(4*c*c-1)*b)
check('alias',sat,2*x==1,2*y==5,4*a==3,4*b==1,a*x+b*y==1,a+b==1)
check('blind',sat,x==Q(1,2),y==1,x+y==Q(3,2),x+y>1)
check('hemisphere',unsat,2*p==1,2*p==1+v,v>0)
check('smallDose',sat,p==Q(1,4),p*x==1,x>1)
check('variance',unsat,p>0,p>=1000000,p*x==1,x>Q(1,1000000))
check('shared',sat,x==1,y==1,z==1,x+y+2*z>x+y,x*y>=z*z)
check('ramp',unsat,x>=0,y>=0,2*x*y>x*x+y*y)
check('lagZero',unsat,x==0,y==1-x/2,y!=1)
check('lagOne',sat,x>2,y==1-x/2,y<0)
check('lagTwo',sat,x>1,y==1-x+x*x/6,y<0)
check('conformal',unsat,6*a==1,2*b==1,3*(b-a)!=1)
check('oneGeometry',sat,x>0,a>=0,c>=0,a*x+6*b==c*x+6*d,b!=d)
check('twoGeometries',unsat,x!=y,a*x+6*b==c*x+6*d,a*y+6*b==c*y+6*d,b!=d)
check('curvedRival',sat,x==1,y==4,z==9,a==2,b==3,d==1,(x-1)*(x-4)==0,(y-1)*(y-4)==0,(z-1)*(z-4)*d!=0)
check('charge',unsat,x*a==a*y,a!=0,x!=y)
check('sameEcho',sat,x>0,y>0,x!=y,a>0,b>0,a*x*x==b*y*y)
check('knownRate',unsat,x>0,y>0,x!=y,a>0,a*x*x==a*y*y)
check('center',sat,x==Q(-1,2),4*y==1-x,y>Q(1,4))
check('cosmos',sat,x>0,y>0,x<1,y>6,a>=0,a<=1,a*x+(1-a)*y==Q(27,5))
