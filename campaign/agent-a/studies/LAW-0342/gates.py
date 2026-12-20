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
norm=2*a+b==2
check("positive_hops",unsat,norm,a>=0,b>=0,a+b<=0)
check("negative_log",sat,norm,a+b<0)
check("S_unique",unsat,norm,a+b==-1,Or(a!=3,b!=-4))
check("zero_log",sat,norm,a+b==0)
check("D_sign",unsat,norm,a+b==0,2*a+3*b>=0)
check("Q_sign",unsat,8*a+4*b+3*c==8,a+b+c==0,8*a+12*b+15*c==0,a+2*b+3*c<=0)
sharp=[16*a+8*b+6*c+5*d==16,a+b+c+d==0,16*a+24*b+30*c+35*d==0,a+2*b+3*c+4*d==-1]
check("limit",sat,*sharp)
check("limit_unique",unsat,*sharp,Or(a!=5,b!=-25,c!=36,d!=-16))
check("bounded",unsat,h>=0,h<1,x<=y+h*x,(1-h)*x>y)
check("no_margin",sat,h==1,x<=y+h*x,x>100*y,y>0)
check("three_event_gain",sat,x==3,y==3,z==-4,m>0,z-m*x*y < -100)
check("cancel_noncover",sat,x==1,y==1,z==1,m>0,z-m*x*y==0)
check("cover",unsat,x!=0,y==0,x-m*y==0)
check("smeared_gain",sat,m>0,a<0,(1+m)*x==1,(1+m)*y==a*x,y < -100)
check("precursor",sat,x>0,x<1,y==-x,y!=0)
check("causal_unbounded",unsat,x>1,y==x*x,y<=1)
check("mix_psd",unsat,m>=0,(1+m)*a*a==6,x*x-2*a*x*y+6*y*y<0)
check("mix_mistune",sat,a==3,x*x-2*a*x*y+6*y*y<0)
check("charge",unsat,a!=0,a*x==a*y,x!=y)
check("neutral_block",sat,a==0,a*x==a*y,x!=y)
check("contact_tail",unsat,x>0,y>=x, y==0)
check("opposite_weights",sat,x>0,x+y==0)
check("double_zero",unsat,t>0,x!=t,a<0,a*(x-t)**2>=0)
check("line",unsat,x>0,m*x==t,y==-t,y+m*(x+(y+t)*a)!=0)
check("sheet",unsat,m>0,m*10**8<=2,a*a+b*b<=4,(1+m*a)**2+(m*b)**2==0)
check("age_J",unsat,x>=1563000000,y<=10**9,y>0,x<y)
check("age_D",sat,x*10**28==107,x>0,x*10**25<1)
check("hidden_blind",unsat,y>0,x*6==(6-6)*y,x!=0)
check("portal",sat,y>0,x*100==y,x>0)
check("forbidden_pair",unsat,m>4833500,h==100000,2*m<=h)
check("open_pair",sat,m==4833,h==13600,2*m<=h)
check("rail",unsat,x>0,y>0,x*a==b,y*a==b,a>0,x!=y)
check("saturation",sat,x>0,y>x,a==0,x*a==y*a)
check("thermal",unsat,t>0,x<0,y>0,t*z==y-x,z<=0)
check("body",sat,x>0,y>0,2*(x-y)*10**15>3*(x+y))
check("same_metric",unsat,x==y,x>0,2*(x-y)>0)
