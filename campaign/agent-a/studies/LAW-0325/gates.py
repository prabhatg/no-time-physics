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
check('power',unsat,e>0,n>0,p>0,f>=0,f+n*p*e<=0)
check('budget',unsat,e>0,n>0,p>=0,n*p*e<=b,p>b/(n*e))
check('gapFall',sat,n==1000,p==Q(1,2),e>0,n*p*e==1)
check('gauss',unsat,r-s==c+d,r-s!=c-p+d+p)
check('hole',unsat,e>0,p>=0,e*(1-p)+e*p!=e)
check('antiSignal',sat,a==1,b==0,c==0,d==1,a+b==c+d,a!=c)
check('pairJoint',unsat,p>=0,p<=1,q>=0,q<=1,r>=0,r<=p,r<=q,1-p-q+r>=0,(p-r)+r!=p)
check('half',unsat,a==Q(1,2),2*a*(1-a)!=Q(1,2))
check('deterministic',sat,p==Q(1,2),q==0,2*p*(1-p)==Q(1,2),q!=p)
check('fork',sat,x+y==1,x==1,u+v==1,u==0,y!=v)
check('harmonic',unsat,q>=0,q<1,1+q+q**2+q**3>1/(1-q))
check('sumstep',unsat,z>0,a>=0,b>=0,(a+b)/z!=a/z+b/z)
check('constant',unsat,q>0,q<1,p>0,p<=p*q)
check('work',unsat,c>0,x*x+y*y==1,c*(1-x)<0)
check('contact',sat,p==1,q==0,a==0,b==1,p*a==q*b,p!=q)
check('purity',sat,x==0,y==1,p==1,r==0,c==1-x,a==p*y,b==r*y,a!=b)
check('rival',unsat,z>=0,z<1,3*(2*z*z-1)-2*z-(4*z**3-3*z)>=0)
check('spectator',sat,z==Q(40,41),a==Q(2,9)*(3*(2*z*z-1)-2*z-(4*z**3-3*z)),a<0)
check('resistance',unsat,a>0,b>0,(x+y)**2*a*b>(a*x*x+b*y*y)*(a+b))
check('clockScale',sat,x==1,y==2,a==2,b==1,x*a==y*b,x!=y)
check('massLength',sat,x==2,y==4,a==4,b==1,x*x*a==y*y*b,a!=b)
check('Ralone',sat,x==1,y==2,a==3,b==6,x*b==y*a,x*a!=y*b)
check('WR',unsat,x>0,y>0,a>0,b>0,x*b==y*a,x*a==y*b,Or(x!=y,a!=b))
check('covariance',unsat,x>y,u<v,p>0,p<1,p*x*u+(1-p)*y*v>(p*x+(1-p)*y)*(p*u+(1-p)*v))
check('neutral',sat,x==1,y==2,a==1,b==0,x*a==a+b,y>x)
check('hbar',sat,x==1,y==2,a==1,b==2,x/a==y/b,x!=y)
check('scaleFix',unsat,x>0,y>0,a>0,a*x*x==a*y*y,x!=y)
