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
check('wick_psd',unsat,x==2*a*a,x<0)
check('connected_third',unsat,x==a*b+2*p*p,y==a*c+2*q*q,z==b*c+2*r*r,
      d==a*b*c+2*(p*p*c+q*q*b+r*r*a)+8*p*q*r,d-a*z-b*y-c*x+2*a*b*c!=8*p*q*r)
check('trace_reflection',unsat,(3*x-Q(1,2))**2!=(3*(Q(1,3)-x)-Q(1,2))**2)
check('cubic_separates',unsat,a*a==b*b,a**3==b**3,a!=b)
check('equilateral',unsat,3*(6144*x**3)**2!=2*(384*x**2)**3)
check('finite_triangle',unsat,11*a>=4,11*b>=4,11*c>=4,-8+16*(a*a+b*b+c*c)+64*a*b*c<=0)
check('collinear',sat,a==1,b==1,c==-1,-8+16*(a*a+b*b+c*c)+64*a*b*c<0)
check('two_bands',unsat,(a-x)**2==(a-y)**2,(b-x)**2==(b-y)**2,a!=b,x!=y)
check('one_band',sat,a==Q(1,6),x==0,y!=x,(a-x)**2==(a-y)**2)
# Unknown common gain permits opposite signs in the ratio of two magnitudes.
check('gain_alias',sat,a==Q(11,54),b==Q(19,108),x==0,y!=x,g>0,g!=1,a==g*(a-y),b==g*(y-b))
check('cancel_species',sat,x==2,y==-2,x**3+y**3==0,x*x+y*y>0)
check('hidden_count',unsat,x>0,2*x*x==x*x)
check('classical_bernoulli',sat,p>0,p<.5,3*(1-2*p)**2==2*p*(1-p))
check('carrier',unsat,x!=0,y==x,z>0,x*x*z*z==0)
check('optical',unsat,a>0,b>a,x==0,y==0,(a*c+d)*x-b*y!=0)
check('length_change',sat,a==1,b==2,x==0,y==0,z==Q(8,15),a*x-b*y+z!=0)
check('conformal',unsat,g>0,x<=0,g*g*x>0)
check('past',unsat,a<=r,r<=b,Or(2*(r-a)>2*(b-a),2*b-r-a+r-a!=2*(b-a)))
check('null_with_tides',sat,x==3*y,x>0,x-3*y==0,x+3*y!=0)
check('calibration',sat,g==2,a==1,b==1,a*b==g**4*c,c>0)
check('external_clock',unsat,x>0,a>0,x*a==x*2*a)
check('density_noise',unsat,a>0,x==a*a,y==(2*a)**2,y!=4*x)
check('variance_loss',unsat,p>=0,p<=1,p*x*x+(1-p)*y*y<(p*x+(1-p)*y)**2)
check('unfixed_transfer',sat,c==1,g==1,h==2,c*g*g!=c*h*h)
check('no_response',sat,c==1,g==0,c*g*g==0)
check('noise_scale',unsat,c>0,g>0,h>0,c*g*g==c*h*h,h!=g)
check('maxwell_fixed',unsat,a==b,b==c,c==d,a*a!=d*d)
check('maxwell_global',sat,a==b,c==d,a==0,c==1,a*a!=c*c)
check('loss_bath',unsat,a>0,b>=0,b<a,a==b)
check('entropic_scale',sat,a>0,b==2*a,g>0,h*2==g,a*g==b*h)
