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
p=Real("p")
check('atom',unsat,x>0,b>=0,b<=x,w>0,(x+b)*y>=w,2*x*y<w)
check('fast',unsat,x>0,b>=0,b<=x,w>0,(x+b)*y>=w,x*x*y<=c,2*c<w*x)
check('signed',sat,x>0,y<0,x+y==0)
check('tube',unsat,p>=0,p<1,x>=0,y>0,y*y<=p*x,(1-p)*y*y>p*(x-y*y))
check('rare',sat,p==Q(1,100),p*x==1,p*x*x>50)
check('thin',unsat,p==Q(1,100),p*x==1,p*x*x<=50)
check('one_pilot_empty',sat,a==0,x==3,y==1-x/2,y<0)
check('negative_one',sat,x>0,x<4,y==1-x/2,y<0)
check('small_one',unsat,x<=1,y==1-x/2,y<=0)
check('small_two',unsat,x<=1,x>=0,y==1-x+x*x/6,y<=0)
check('negative_two',sat,x>1,y==1-x+x*x/6,y<0)
check('pilot_bias',sat,x==1,y==1-x/2,y!=1)
check('common',unsat,a>=0,b>=0,c>=0,8*a+4*b+3*c==8,a+b+c<=0)
check('two',unsat,2*a+b==2,a+b<=0,a<2)
check('pair',sat,2*a+b==2,a+b<0)
check('bridge',unsat,a==1+4,b==-9-16,c==16+20,d==-8-8,a+b+c+d!=0)
check('bd_prop',unsat,16*a+8*b+6*c+5*d==0,16*a+8*b+6*c+5*d==16)
check('same_sign',sat,8*a+4*b+3*c==8,a+b+c==0,8*a+12*b+15*c<0)
check('opposite',sat,8*a+4*b+3*c==8,a+b+c==0,8*a+12*b+15*c>0)
check('curvature',unsat,y>0,(6*x-1)*y==2*y,2*x!=1)
check('shear_blind',sat,y==0,(6*x-1)*y==2*y,2*x!=1)
check('symmetry',unsat,x*a==a*y,a!=0,x!=y)
check('dark',unsat,x*6==(6-6)*y,x!=0)
check('quiet_site',unsat,4*y*z>=x*x,y>=0,z>=0,x>0,y+z<x)
check('squeeze',sat,4*y*z>=1,y>0,y<Q(1,1000))
check('incompatible',unsat,4*y*z>=1,y>0,y<Q(1,1000),z<=250)
check('miss',sat,p==Q(1,12),p*x==1-p,x>1)
check('coarse',unsat,p==Q(1,12),p*x==1-p,x<Q(1,100))
check('area',sat,x*y==1,x>0,y>0,x!=y)
check('phase',sat,x*x==1,y*y==1,x!=y)
check('heat',sat,x>0,y>0,x!=y,x*y==1)
check('rescale',sat,x>0,y>0,x!=y,a>0,b>0,a*x**4==b*y**4)
