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
h,k,m,g,w,L=Reals('h k m g w L')
check('support',unsat,u+a+d+b==0,v+a-d==0,Or(2*d!=v-u-b,2*a!=-v-u-b))
check('massless',unsat,t+v+a+d==0,v-t+a-d==0,L>0,L*e<=t+L*L*v+a*L*L+d,e>0)
check('stable',sat,m==1,t==1,e>0,e*e==m*m+t*t,k*e**3==m**4,k>0)
check('offset',sat,b==2*k,k>0,d>k,d==1,k-b<0,d-b/2>0)
check('massless_offset',sat,b<0,d>0,k<0,k-b>0,k==-1)
check('winding_integer',unsat,d==1,w>=1,d==2*w*w)
check('shift',unsat,L*b-b*L**2/2-b/2!=-b*(L-1)**2/2)
check('invariant',unsat,x+3*b+3*(k-b)!=x+3*k)
check('cubic_rival',sat,x==0,k==1,c==1,x+3*k!=x+c+3*k)
check('stability',unsat,k>0,m>0,k*x*x+m*y*y==0,Or(x!=0,y!=0))
check('clock_shell',sat,k>0,k==1,x==1,p<0,k*x*x+p==0)
check('threshold',unsat,x>0,y>x,x*(x+1)**3==64*(3*x+4),y*(y+1)**3==64*(3*y+4))
check('charge5',sat,x==5,x*(x+1)**3<64*(3*x+4))
check('charge6',sat,x==6,x*(x+1)**3>64*(3*x+4))
check('schur',unsat,h*(k*x*x+2*g*x*s+h*s*s)!=(h*k-g*g)*x*x+(h*s+g*x)**2)
check('nonnegative',unsat,b>0,v>0,w>0,u*(v+w)==b*v*w*(x-y)**2,u<0)
check('strict',unsat,b>0,v>0,w>0,x!=y,b*v*w*(x-y)**2==0)
check('equal_slopes',sat,b==1,v==2,w==3,x==y,x==1,u==0,u*(v+w)==b*v*w*(x-y)**2)
check('contact',unsat,(v+w)*(v*x*x+w*y*y)-(v*x+w*y)**2!=v*w*(x-y)**2)
check('overlap_switch',sat,k==Q(4,1000),h==7,g==Q(1,4),k*h<g*g,k>0)
check('switch_box',unsat,k>=.00426,k<=.00427,b==.25,v>=12.86,w>=26.10,x-y>=.0661,k*(v+w)>=b*v*w*(x-y)**2)
check('switch_shift',sat,k==.00426,u==.00943,b==-.01,k-u<0,k-u-b>0)
check('dissipate',unsat,a==-k*x-g*s,f==-(g*x+h*s),u>=0,y*a+(k*x+g*s)*y+(g*x+h*s)*u*f>0)
check('passive',unsat,k>0,t>0,x>0,q<=k,(x*x+k)*(1+t*x)==q)
check('growth',sat,k==1,t==1,x==1,q>k,(x*x+k)*(1+t*x)==q)
check('clock_scale',sat,x==2,y==3,a>0,b>0,a*x==1,b*y==1)
check('known_rate',unsat,a>0,x>0,y>x,a*x==a*y)
check('single_gap',sat,x==y,x==1,a==2,b==3,x+a!=y+b)
check('hot_variance',sat,v==1,w==2,x==1,y==1,x*v!=y*w)
check('negative_beta',sat,v==1,w==2,b==-1,x==1,y==2,b*v*w*(x-y)**2<0)
