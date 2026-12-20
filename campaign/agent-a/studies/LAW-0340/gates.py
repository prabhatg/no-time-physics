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
check('resolvent',unsat,n>0,e>=0,e*n<1,x>=0,a>=0,x<=a+n*x*e,x*(1-n*e)>a)
check('large_error',sat,n==4,e==Q(1,4),a==1,x==200,x<=a+n*x*e)
check('pick',unsat,y>0,t>0,y*(x+t)-x*y<=0)
check('deformed',unsat,c>=0,c<Q(1,2),1+c*(t*t-4*t+2)<=0)
check('cut_zero',sat,c==Q(1,2),t>0,1+c*(t*t-4*t+2)==0)
check('linear_unique',unsat,u+v==1,u+2*v==1,v!=0)
check('pole_negative',unsat,x>=Q(5963,10000),x<=Q(5964,10000),c==3,1-x+c*(4-7*x)>=0)
check('wrong_sign',sat,c==3,t==2,1+c*(t*t-4*t+2)<0)
check('stable_surrogate',unsat,w>=0,(t-3)*t*t*w*(3-t)>0)
check('high_frequency',unsat,t>=0,s>=t,s>0,w>0,x*(s+t)>=w,2*s*x<w)
check('repaired',unsat,t>0,(1-t/6)*(3-t/2)<0)
check('middle',unsat,x>0,x!=Q(1,6),2*x*t==6*x+1,(1-x*t)*(6-t)>=0)
check('unphysical',sat,t==8,(3-t/2)<0)
check('overshoot',sat,t==4,(1-t/3)*(3-t/2)<0)
check('undershoot',sat,t==8,(1-t/12)*(3-t/2)<0)
check('spectral_sign',unsat,a>0,y>0,u>0,v>0,a*a*y*v+a*y*u<=0)
check('mass_factor',unsat,x>=0,y>0,y*(1+x)==1,y>1)
check('projection',unsat,(If(x>0,x,0)-If(y>0,y,0))**2>(x-y)**2)
check('wedge',unsat,(x*y+a*u*v)*((2*t-1)*u*v)-((2*t-1)*(x*y+a*u*v)+2*u*y)*u*v!=-2*u*u*v*y)
check('bank',unsat,u>=0,v>=0,u<=2*a*b,v<=2*c*d,(u+v)**2>4*(a*a+c*c)*(b*b+d*d))
check('cancellation',sat,x==Q(1,960),y==-x,z==Q(1,1200),2*z>=Abs(x+y),2*z<Abs(x)+Abs(y))
check('cost',unsat,v>0,4*v*u>=1,2*w+1>=u+v,4*v*(2*w+1-v)<1)
check('ruler',unsat,a>0,b>0,x==u*b,y==v*a,z==a*b,x*y!=z*u*v)
check('duration_twin',sat,x==1,y==3,z==5,x<y,y<z,x*x<y*y,y*y<z*z,z-x!=z*z-x*x)
check('no_length',sat,x==0,y>0,z==0,u>0,x*y!=u*(1+z))
check('fixed_scale',unsat,x>=0,x<=1,x**5>=10**23)
check('no_ceiling',sat,x==10**5,x**5>=10**23)
check('overlap',unsat,v>=0,v*b>=t*t,1+5*v/8+(v*b-t*t)/16<1)
check('paths',sat,t==1,u==v+t,v==0,u!=v)
check('same_calibration',sat,c==Q(1,4),1+c*(2-4+2)==1,1+c*(6-8+2)==1,2+4*c!=2)
check('one_density',unsat,t>0,r>0,t!=r,t**5==r**5)
