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
n,g,h,k=Reals('n g h k')
check('line_bound',unsat,a>=1,d>=a-1,c>0,c*d<c*(a-1))
check('distorted',sat,a==2,d>a-1)
check('rotation',unsat,a*d-b*c==1,a*a+b*b+c*c+d*d<2)
check('thermal_id',unsat,x==a+b+c,y==x+2*(a+b),p==(y-x)/2,Or(p-a!=b,x-p!=c))
check('cold_alias',sat,a==1,b>0,c>0,a+b==a+c)
check('dark_heat_alias',sat,d>0,a>0,x==2*d+a,y==d+a+b,b>0,x==y,b==d)
check('mixture',unsat,p>=0,p<=1,p*x*x+(1-p)*y*y<(p*x+(1-p)*y)**2)
check('different_weights',sat,p==1/4.,q==3/4.,p*(1-p)==q*(1-q))
check('ambiguity',unsat,p*(1-p)==q*(1-q),p!=q,p+q!=1)
check('stress_factor',unsat,a>0,b>0,u>0,x==3*u*a*b*b/2,x==3*u*a*b*b)
check('linear_miss',unsat,a*b*u>0,(x+y+x-y)/2==x+a*b*u)
check('noise_cov',unsat,(a*x+b*y)**2+(c*x+d*y)**2<0)
check('non_psd',sat,a==1,b==2,c==1,x==1,y==-1,a*x*x+2*b*x*y+c*y*y<0)
check('bell_pressure',unsat,x>0,y==x*x*(1+1)/2,z==x*x*(1-1)/2,y==z)
check('pump_cutoff',unsat,x>=0,y>=0,x+y==0,x>0)
check('pump_gain',sat,x==1,y==3,x+y==4)
check('chsh',unsat,x>=0,e>=0,s*s+x*x==1,z*z==e*e+s*s,z>1,e<=x)
check('partial',sat,x==.6,e==.9,s==.8,z*z==e*e+s*s,z>1)
check('classical',unsat,a*a==1,b*b==1,c*c==1,d*d==1,a*(c+d)+b*(c-d)>2)
check('scale_alias',sat,x==2,y==3,a==4,b==6,x*p==a*q,p>0,y*p==b*q)
check('atomic',unsat,x>0,a==2*x,p>0,x*p==a*p)
check('same_cone',unsat,a==b,x==2*a+3,y==2*b+3,x!=y)
check('relational_shortcut',sat,a==0,b==1,x==1-a/1000,y==1-b/1000,x!=y)
check('gauge_ratio',unsat,c>0,a>0,b>0,x*b==a,y*c*b==c*a,x!=y)
check('remote_square',sat,a==1,b==-1,c==0,d==0,a+b==c+d,a*a+b*b!=c*c+d*d)
check('no_remote_linear',unsat,a+b==c+d,p*(a+b)!=p*(c+d))
check('global_temperature',unsat,a>0,b>0,a!=b,t>0,a*t==b*t)
check('fluctuating_T',sat,a==1,b==2,x*a==1,y*b==1,(x+y)*(a+b)>4)
check('loss_of_phase',sat,e==0,x>0,s*s+x*x==1,s>0,s*s+e*e<1)
check('mass_gate',unsat,x>=.65,x<=.84,x>=.99)
check('symmetry_null',unsat,a>0,b==0,b*b>=2*a*a)
