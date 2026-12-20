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
check('link_bound',unsat,m>0,a<=Q(1,2),x>=(1-a)*m,v<=70*m,v*m>280*x*x)
check('link_precision',unsat,m>=10**10,a<=Q(1,2),x>=(1-a)*m,v<=70*m,10**6*v>=x*x)
check('empty',sat,m==0,x==0,v==0)
check('blocking',sat,x==1,y==1,z==1,x+y*(1-z)<x+y)
check('same_mean',sat,x==1,y==0,z==2,(y+z)/2==x,(y*y+z*z)/2>x*x)
check('noise',unsat,x>=0,y>=0,z==x+y,z<x)
check('cross',sat,x==1,y==1,z==1,z*z<=x*y,x+y+2*z>x+y)
check('bank',unsat,960*x==1,960*y==-1,v>=0,4*v>=(Abs(x)+Abs(y))**2,960**2*v<1)
check('classical_mixture',sat,x==0,y==1,z==1,x==0,y*z>0)
check('derivative',unsat,(1-t/6)*(3-t/2)!=(t-6)**2/12)
check('unique',unsat,x>0,x!=Q(1,6),2*x*t==6*x+1,(1-x*t)*(6-t)>=0)
check('two_poles',unsat,y!=0,1+x*t==0,y*t==0)
check('shared',unsat,x>0,y>0,t>=0,(x*y+t*x)*y!=(y+t)*x*y)
check('mixed_gram',sat,x==2,y==1,t==3,x*y+t*y!=x*(y+t))
check('ratio',unsat,a>0,d>=0,d<1,t>=0,b>=(1-d)*a,b<=(1+d)*a,Abs(a-b)*(1-d)>d*(b+t))
check('stiffness',unsat,x>0,y>0,x*y>=a*a,u*u+v*v>0,x*u*u+2*a*u*v+y*v*v<0)
check('gain',sat,x==Q(5,2),a==1,1-a*a*x<0)
check('line',unsat,x==(1-Q(6,6))*y,x!=0)
check('leak',sat,x==0,y==1,z==Q(1,100),(x+z*y)**2>0)
check('spectrum',unsat,a>=1,6*y==a*x,y!=0,x==0)
check('mix_charge',unsat,t!=0,t*a==t*b,a!=b)
check('hidden_charge',sat,t==0,t*a==t*b,a==1,b==0)
check('black_box',sat,x==1,y==0,z==2,x*x<=z,x*x>y)
check('mass_shift',unsat,a>0,b>a,u*a==24,v*b==24,u==v)
check('occupation',sat,a==3,b==0,c==1,a*b!=a*c)
check('pressure',unsat,t>=0,m>=0,x>0,x==3*(t+m),v*x==t,3*v>1)
check('fitted',sat,t==Q(4717,1000),t>Q(27,10),t<Q(108,10),t/10<Q(27,10))
check('weak_success',unsat,x>=0,x<=Q(24,1000),y>=0,y<=Q(11,10000),x+y>=Q(5,100))
check('normalization',sat,x==1,y==2,x!=y,x*x*4==y*y)
check('same_counts',sat,t==1,x==1,y==3,x!=y,t*x==1)
# Encode the actual 4-node poset by its six edge indicators. Sum over
# transitive closure and test whether two interval ranks force link count.
i,j,k,l,o,p=Ints('i j k l o p')
base=[And(t>=0,t<=1) for t in [i,j,k,l,o,p]]+[i*l<=j,i*o<=k,j*p<=k,l*p<=o,k==1,i*o+j*p==2]
for name,trigger in [('parallel',l==0),('serial',l==1)]:
    check(name,sat,*base,trigger,logic='QF_NIA')
check('link_count_cap',unsat,*base,o*(1-l*p)+p!=2-l,logic='QF_NIA')
check('upper_sheet',unsat,x>=0,y>0,x*x-y*y<0,2*x*y>0,x==0)
check('mass_bound',unsat,x>0,y>=Q(9,10),y<=Q(11,10),e>0,2*x*y>=e,2*x*y<=Q(14,10)*e,Or(x<Q(45,100)*e,x>Q(8,10)*e))
check('cross_missed',sat,t==6,y==1,x==(1-t/6)*y,x==0)
