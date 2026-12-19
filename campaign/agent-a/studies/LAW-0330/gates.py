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
check('iso_shape',unsat,x*x+y*y+z*z==1+2*x*y*z,-8+16*(x*x+y*y+z*z)-64*x*y*z!=8-32*x*y*z)
check('line_null',unsat,x*x+y*y+z*z==1+2*x*y*z,-4+4*(x*x+y*y+z*z)-8*x*y*z!=0)
check('threshold',unsat,x>=0,y>x,x*x+6*x-3==0,y*y+6*y-3==0)
check('bracket',sat,x>Q(36,100),x<Q(64,100),x*x+6*x-3==0)
check('angular_sign',sat,x==1,y==1,z==1,8-32*x*y*z<0)
check('pair_ambiguity',sat,x!=y,x==0,(1-6*x)**2==(1-6*y)**2)
check('third_lifts',unsat,x!=y,(1-6*x)**3==(1-6*y)**3)
check('energy_scale',unsat,k>0,h*h*k<4,k*(1-h*h*k/4)<=0)
check('unstable',sat,k==12,h==.6,k*(1-h*h*k/4)<0)
check('variance_floor',unsat,d>0,a>=0,b>=0,c>=0,(a+d)*(b+d)*(c+d)<d*d*d)
check('noisy_match',sat,d==Q(39,25),a==1,b==2,c==3,x==d,(a+d)*(b+d)*(c+d)==(a+x)*(b+x)*(c+x))
check('wrong_stencil',sat,a==1,b==1,q==0,(a-b)==0,(a-q)**2+(b-q)**2>0)
check('flux',unsat,p==(v+x)*(z-y)/2,q==(x+v)*(y-z)/2,p+q!=0)
check('opposite',unsat,x!=0,x**3+(-x)**3!=0)
check('fixed_phase',unsat,u>0,x!=y,(1-6*x)*u==(1-6*y)*u)
check('dc_lost',sat,a==0,x!=y,a*(1-6*x)==a*(1-6*y))
check('rate_alias',sat,a==2,x==1,p>0,q>0,a*p==x,x==a**4*q)
check('rate_fixed',unsat,a>0,x>0,a*x==2*a*x)
check('slope',unsat,x>0,y>x,b>0,x*y>0,b*x>=b*y)
check('spin',unsat,a+b+c==0,x==y,y==z,a*x+b*y+c*z!=0)
check('spin_break',sat,a+b+c==0,x!=y,a*x+b*y+c*z!=0)
check('mean_field',unsat,x>0,p==0,x*x==p)
check('contact',sat,a==1,b==-1,c==0,a+b+c==0,a*a+b*b+c*c>0)
check('weight_alias',sat,x==0,y==Q(1,3),p==1,q==-1,p*(1-6*x)==q*(1-6*y))
check('shared_positive',unsat,p>0,q>0,p*(1-6*0)==q*(1-6*Q(1,3)))
m=Real('m')
check('dilation',unsat,y>0,m>=0,(x+y+m)+(y-x)==0)
check('deficit',sat,a==1,b>0,y==a-b/4,y==Q(9,10))
check('no_simple_transfer',sat,c==1,x==1,y==2,c*x*x!=c*y*y)
