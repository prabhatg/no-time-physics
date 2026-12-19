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
check('multiplier',unsat,2*a+3*b==2,a+2*b==0,Or(a!=4,b!=-2))
check('quadratic',unsat,4*a+6*b+9*c==4,a+2*b+4*c==0,b+4*c==0,Or(a!=16,b!=-16,c!=4))
check('cancel',unsat,b==32*a,a==b,a!=0)
check('simple',sat,a+2*b==0,b!=0,2*a+3*b==2)
check('slope',unsat,2*a+3*b==2,a+b==1,a+2*b==0)
check('volume',unsat,a==4,b==2,(a-b)*x==0,x>0)
check('unbounded',sat,a==4,b==2,x>0,(a-b)*x>10)
check('shear_trace',unsat,x>.973,x<.975,y>.021,y<.023,Abs(x-y)<.05)
check('double_gate',unsat,x>=.99654,x<=.99656,y>=.95070,y<=.95074,Or(Abs(x-1)>=.05,Abs(y-1)>=.05,Abs(x-y)>=.05))
check('reserve_low',unsat,x>.98,y<.910,Abs(x-y)<.05)
check('reserve_high',unsat,x>.9974,x<.9977,y>.9702,y<.9706,Or(Abs(x-1)>=.05,Abs(y-1)>=.05,Abs(x-y)>=.05))
check('fixedA',unsat,x>=-.002369,x<=-.000497,y<-.00267,x==y)
check('fixedB',unsat,x>=-.001309,x<=.000231,y<-.00267,x==y)
check('fixedBzero',sat,x>=-.001309,x<=.000231,x==0)
check('transport',unsat,a>0,b>0,c>0,x*b==a,y*(c*b)==c*a,x!=y)
check('swapped',sat,a>0,b>0,c>0,d>0,a<=2*b,c<=2*d,c>2*b)
check('intensity',unsat,(b+x*a)**2-2*a*(c+x*b+x*x*a/2)!=b*b-2*a*c)
check('path_sign',sat,x!=y,a>0,b<0,(a*x+b*y)**2-(a+b)*(a*x*x+b*y*y)>0)
check('color',unsat,2*x*x==3,2*x**4==3)
check('fourth',sat,x>0,2*x*x==3,2*x**4>3)
check('inverse',sat,a>0,b>0,x>0,y>0,x!=y,x*a==1,y*b==1)
check('same_metric',sat,x>0,y>x,a>0,b>0,a*x**4==b*y**4)
check('density_fixed',unsat,x>0,y>x,a>0,a*x**4==a*y**4)
check('wider',sat,a+b==1,a>0,b>0,a*a+b*b<1)
check('norm',unsat,a*x+b*y==0,(a+x)**2+(b+y)**2<a*a+b*b)
check('hard_null',unsat,x>0,y>0,a>=0,a<b,b<1,x-y>=b*(x+y),x<=y*(1+a))
check('order_gap',sat,a>0,b>0,a<b,x>0,y>0,x<y,(1+a)*x<y,(1+b)*x>y)
check('density_transfer',unsat,x>0,y>0,a>0,4*a*y**4==a*x**4,2*y*y!=x*x)
check('dark',sat,x>0,y>0,a==x,b==x+y,b>a)
# First six rising factorial coefficients for Q and derivative at rational p.
from fractions import Fraction as F
def poly(p,coeffs):
    h=F(1);g=F(0);A=B=0
    for j,v in enumerate(coeffs):
        A+=RealVal(str(h))*v;B+=RealVal(str(g))*v
        g=(h+g*(p+j))/(j+1);h=h*(p+j)/(j+1)
    return A,B
V=[a,b,c,d,e,f]
constraints=[poly(i,V)[0]==0 for i in (F(1,2),1,F(3,2),2)]
constraints.extend([3*poly(F(3,2),V)[1]==-2,poly(2,V)[1]==0])
check('unique_six',unsat,*constraints,Or(*[i!=j for i,j in zip(V,[16,-344,1536,-2744,2176,-640])]))
check('five',unsat,*constraints,f==0)
check('six',sat,*constraints)
# Widened rational intervals from steps.log, rates measured in GeV^3.
k=Real("k")
check('cellProton',unsat,k>=6*10**18,k*10**44<=1)
check('cellNu',unsat,k>=.019,k*10**61<=1)
check('massCompton',sat,k*10**54>3,k*10**54<7,k*10**44<=1)
check('cluster',unsat,k*10**24>1,k*10**39<2)
check('atoms',sat,k*10**42>=1,k*10**42<=3,k*10**39<2)
check('shell',unsat,t>0,2*a>t,2*b>t,a+b<=t)
check('lengthSpread',sat,x>.2,x<.365,x>.179,x<.277)
check('rank',unsat,x>=.99,b<.5,Abs(x-b)<.05)
