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
# Ground rational enclosures strictly wider than symbol.py interval outputs.
check('negative12',unsat,-21915<=1000000*r,1000000*r<=-21914,r>=0)
check('negative16',unsat,-56356<=1000000*r,1000000*r<=-56355,r>=0)
check('cut_flip',sat,3276<10000*r,10000*r<3277,-220<10000*s,10000*s<-219,r*s<0)
check('mass_shell',unsat,12209<100000000*r,100000000*r<12211,r==0)
check('filter_low',unsat,10005213<10**7*x,10**7*x<10005214,4*x-3*x<=1)
check('equal_static_light',unsat,y>=0,z>=0,a+y+z==a+3*y/4,y+z>0)
check('gap_rival',sat,x>1,x==1+3*y/4,x==1+y+z,y>0,z<0)
check('local_einstein',unsat,2*a+b==0,a>0,b>=0)
check('contact',sat,2*a+b==0,2*c+d==0,c==2*a,a>0)
check('unstable',sat,c>0,x>0,s>0,r>c,c*(s+x)==x*r)
check('healthy',unsat,c>r,r>0,s>0,x>0,c*(s+x)==x*r)
check('shear_sign',unsat,1279<=10000*a,10000*a<=1280,6*b<1,20*b==3,a-b>=0)
check('trace_mirror',sat,x>=0,y>x,(1-6*x+1)**2==(1-6*y+1)**2,(1-6*x+2)**2!=(1-6*y+2)**2)
check('deriv_shift',unsat,x==a-6*b*c,y==d-6*b*c,x-y!=a-d)
check('mass_contact',sat,x==a-6*b*c,y==x-4*q,q>0,y!=x)
check('transfer',unsat,d==s-4*(a+b),d>0,4*b*d!=(s-4*a)*d-d*d)
check('mixture',unsat,a>0,b>0,c<d,(a+b)*x==a*c+b*d,Or(x<=c,x>=d))
check('ricci',sat,x>0,10*x==1,y==(1+x/2)**2,y>1.10)
check('neutral',sat,a>0,b>a,c>0,b==a+c)
check('kms',unsat,t>0,a>0,x*a*(1+t)**2==a*t**2,x>=1)
check('twin',sat,x==1,y==2,4*a==1,2*b==1,a*y==b*x,(a+1)*y!=(b+1)*x)
check('flux_alias',sat,x==1,y==2,a==1,b==2,a*y==b*x)
check('flux_bend',unsat,a>0,b>a,t>0,2*a*t*t==2*b*t*t)
check('rankA',unsat,10000*x>=100,10000*x<=334,4*x==1)
check('rankB',unsat,10000*x>=80,10000*x<=192,4*x==1)
check('changeA',unsat,r>=.00109,r<=.00801,x<=-.00267,x==r)
check('changeB',unsat,r>=-.000041,r<=.00237,x<=-.00267,x==r)
check('offset',unsat,a+c==x,b+c==y,b<a,y>x)
check('different_offset',sat,a+c==x,b+d==y,b<a,y>x)
check('scale_free',sat,a>0,b>a,x>0,y>0,a*x*x==b*y*y)
check('fixed_density',unsat,a>0,x>0,y>0,a*x*x==a*y*y,x!=y)
