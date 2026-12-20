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
# Frequencies 1,3,5 in units where the sample is pi/2.
# Integer sine folds (+,-,+). D=Z/omega. The 2nd grid is a subgrid.
check('commensurate',sat,x==0,y==0,z==1,u>0,v>0,w==0,
      x+3*y+5*z==u+3*v+5*w,x-y+z==u-v+w,x+y+z!=u+v+w)
# Mixed signs from three distinct lines vs one, sin products handled analytically.
check('irrational_carrier',sat,a==1,2*b*b==1,b>0,c*2==1,a+b>c,b+c>a,c+a>b,
      x==a+b+c,x==(a+b-c)+(a-b+c)+(b+c-a),3*x>x)
check('pair_rigid',unsat,w>0,z>0,x!=y,(w+z)*(w*x*x+z*y*y)==(w*x+z*y)**2)
check('one_rate_rival',sat,x==1,y==4,z==16,0<w,w<1,
      w/(1+x)+(1-w)/(1+z)==1/(1+y),w+(1-w)/4!=RealVal(1)/2)
check('two_rate_schur',unsat,a>0,b>a,y!=0,b*(a*x-y*y)==a*(b*x-y*y))
check('zero_port',sat,x!=y,x>0,y>0,w==0,w*x==w*y)
check('tiny_leak',sat,x==1,10000000000*y==1,100000000*w==1,
      (1-w)+w/y>100, w*(x*x-y*y)**2< RealVal('0.000001'))
check('two_moments',unsat,x!=y,a+b==c+d,a*x+b*y==c*x+d*y,a!=c)
check('thermal_blind',sat,x==1,y==1,a==0,b==1,x*(2*a+1)!=y*(2*b+1))
check('signed_vs_absolute',unsat,u>=0,v>0,u-v==u+v)
check('static_variance',sat,x==1,y==1,u==0,v>0,x+u!=y+v)
check('xi_single',sat,x>=0,y>=0,r>0,x+r/6==y+r/2,x!=y)
check('xi_double',unsat,r!=s,x+r/6==y+r/2,x+s/6==y+s/2)
check('action_gate',unsat,x>=8,x**4*y<=2442,5*y>=3)
check('source_sign',unsat,x>0,y<0,x==y)
check('source_gap',unsat,x>0,10000*y>x,10**16*z<x,100*z>=99*y)
check('counterterm',sat,x==1,y==0,z==3,a+x==z,b+y==z,a!=b)
check('three_backgrounds',unsat,a+b==x,a+2*b==y,a+3*b==z,x-2*y+z!=0)
check('mass_scale',unsat,x>0,x<=RealVal('.3'),x*x*y*y==6,y>0,y<8)
check('scarce_echo',unsat,x>0,x<=RealVal('.3'),1200*y==x*x,40000*y>3)
check('free_rate',sat,x==1,y==2,x*x*u==y*y*v,u>0,v>0)
check('equal_cones',unsat,x>0,y>0,x*x==y*y,x!=y)
check('stencil',unsat,x+y==0,x-y==0,x!=0)
check('single_species',unsat,0<x,x<1,3*y==x,3*y>=1)
check('two_species',unsat,3*y==2*x+x*x,3*(1-y)!=(1-x)*(3+x))
check('center_rival',sat,x>0,x<1,y==x/2,x!=y)
check('zero_fourier',sat,x==0,x*y==x*z,y!=z)
check('tail_upper',unsat,u>0,u<1,c>=-1,c<=1,1-2*u*c+u*u>(1+u)**2)
check('negative_bare',sat,x>0,12*x<1)
check('thermal_factor',unsat,a>b,b>0,x>0,a*x==b*x)
