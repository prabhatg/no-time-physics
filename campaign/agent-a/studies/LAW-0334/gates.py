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
check('rankTwo',unsat,a*(2*u-v)+y*(3*u/2-v/2)+z*v!=2*(a+3*y/4)*u+(a+y+z-2*(a+3*y/4))*v)
check('opticalBlind',sat,a==Q(1,2),y==Q(1,2),z==0,b==Q(7,8),c==0,d==Q(1,8),a+y+z==b+c+d,4*a+3*y==4*b+3*c,a!=b)
check('scalarOnly',unsat,a==0,y==0,4*h==4*a+3*y,h>0)
check('masslessNeeded',unsat,a==0,y>=0,z>=0,4*h==4*a+3*y,g==a+y+z,4*h>3*g)
check('ghost',sat,a==0,y>0,z<0,g==y+z,g==1,h==1,4*h==3*y)
check('positivePole',unsat,x>0,m>=0,f*(x+m)==x,Or(f<=0,f>1))
check('product',unsat,x>0,p>0,p!=x,m>=0,u*(p+m)==p,v*(x+m)==x,p*v-x*u!=(p-x)*v*u)
check('contact',unsat,p*(a*x+b*x*x)-x*(a*p+b*p*p)!=-b*x*p*(p-x))
check('negativeWeight',sat,p>x,x>0,r*(p-x)==-x,r<0)
check('noiseLower',unsat,y>=0,z>=0,e>=0,g+e>=a+y+z,h-e<=a+3*y/4,4*h-3*g-7*e>a)
check('noiseUpper',unsat,y>=0,h+e>=a+3*y/4,a>h+e)
check('sharpNoise',sat,a==1,y==0,z==0,e==Q(1,1000),g==a-e,h==a+e,4*h-3*g-a==7*e)
check('unequalWindow',sat,x==3,y==4,4*x==3*y,x!=y)
check('support',sat,x>0,y==-x,x+y==0)
check('traceFree',unsat,-(a*a+b*b)/2+(a*a+b*b)/2+(a*a-b*b)/2+(b*b-a*a)/2!=0)
check('massiveLoad',unsat,a>0,b!=0,x==y-a*b*b,x>=y)
check('scalarWork',unsat,v*(-x*a-y*b)+a*v*x+b*v*y!=0)
check('untracked',sat,a==1,b==0,x==0,a*x==b*x,y>0,y*a!=y*b)
check('gauge4',unsat,x>0,a>0,b*x**4==1,b*x**4*a!=a)
check('varyGauge',sat,x==2,g==1,k==g*x**4,k!=g)
check('compensated',unsat,x>0,r>0,y*x*x==r,y*x*x*a!=r*a)
check('countBreaks',unsat,r>0,x>y,y>0,r*x*x<=r*y*y)
check('rankRival',sat,x==2,y==1,r>0,s>0,x*x*r==y*y*s,r!=s)
check('invariantClock',unsat,x*y!=x*z,y==z)
check('clockBlind',sat,a==0,b!=0,a*b==0)
check('universalEta',unsat,x==y,k*(x-y)!=0)
check('tunedEta',sat,a!=b,c!=0,d!=0,(a-b)*c+d==0)
check('gamma',unsat,x>=0,y*(1+x)==-2*x,y>0)
check('positiveKMS',unsat,b>0,q*(1+b)==b,Or(q<=0,q>=1))
check('fourth',sat,t==1,x==0,b==0,c==2,a==1,t*c-2*x*b-2*(t*t-x*x)*a==0,d==0,d!=3*(t*t-x*x)*a+6*x*b)
check('hiddenTriple',sat,a==1,b==8,k==Q(1,64),a*(b+k)!=b*(a+k))
check('nullEdge',unsat,x<1,x> -1,k>0,y*((1+x)*k+(1-x))==(1+x)*k-(1-x),Or(y<=-1,y>=1))
