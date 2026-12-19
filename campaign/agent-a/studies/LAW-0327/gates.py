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
check('tune',unsat,u>0,a>0,u*a*(x+y+z)==0,x!=-(y+z))
check('finiteDetune',sat,x>0,10000*x==1,100*x<1,20000*x>1)
check('stress',unsat,x*x+y*y==1,a*(1-x)+u/2*(p*(1-x)-a*b*y*y+(1+a*(1-x))*(c+b*(1-x)))!=u*c/2+(a+u*(p+a*c+b)/2)*(1-x)+u*a*b*(x*x-x))
check('single',unsat,k>0,a+b==d+e+k,a-b==d-e+k,a+c==d,a-c==d)
check('two',sat,x==1,y==-1,a==x+y,b==x*y,c==-b,a==0,b!=c)
check('mixture',unsat,x!=y,z>0,u>0,u<1,z*(u*x*x+(1-u)*y*y)==z*(u*x+(1-u)*y)**2)
check('covariance',sat,x==1,y==-1,u==Q(1,2),u*x+(1-u)*y==0,u*x*x+(1-u)*y*y==1)
check('visibility',unsat,x*x+y*y==1,x>0,y>=1)
check('dark',sat,a==1,b==Q(3,5),x==Q(1,50),a*x==b*y,x!=y)
check('wedge',unsat,a*d-b*c==1,(a*x+b*y)*(c*r+d*s)-(a*r+b*s)*(c*x+d*y)!=x*s-y*r)
check('projective',unsat,a*d-b*c==1,(a*x+b)*(c*y+d)==(a*y+b)*(c*x+d),x!=y)
check('distortion',sat,a==0,b==1,c==2,d==3,x==a*a,y==b*b,z==c*c,u==d*d,(x-z)*(y-u)*(a-d)*(b-c)!=(x-u)*(y-z)*(a-c)*(b-d))
check('norm',unsat,a*d-b*c==1,(a*a+b*b+c*c+d*d)**2-(b*b+d*d-a*a-c*c)**2-4*(a*b+c*d)**2!=4)
check('ratioAlias',sat,r>0,s==2*r,r*x==s*y,x==1,y!=x)
check('clockMean',unsat,x>0,y>0,z>0,x==z*u,y*u==z,x*y!=z*z)
check('lapse',unsat,a>=0,b>=0,x+a*x==y,y+b*y+a*x==1,Or(x<=0,y<=0))
check('negativeVacuum',sat,a==-2,x+a*x==1,x<0)
check('boundary',unsat,h>0,x+h*q==1,y+h*q==1,x!=y)
check('signal',sat,h==1,x+h*q==1,y+h*p==1,p!=q,p==0,q==Q(1,5),x!=y)
check('branches',sat,2*x-y==1,2*y-x==0,2*a-b==0,2*b-a==1,x!=a,x+y==a+b)
check('wave',unsat,x==0,y==0,z==0,a==x+y-z,a!=0)
check('gauge',unsat,r>0,s>0,g>0,x*(s*g)==r*g,x*s!=r)
check('wrapping',sat,x==Q(1,8),y==x+2,t==1,y>t,x<t,y-2==x)
check('swap',unsat,a>0,b>0,x>0,y>0,(a*x)*(a*y)*b*b!=(b*y)*(b*x)*a*a)
check('bias',sat,x==1,100*y==98,a*x==b*y,b==1,b!=a)
check('virial',unsat,a+b+c==0,x==r+a+b+c,x!=r)
check('wall',sat,p==1,q==-1,p!=0,p+q==0)
check('pressureCharge',unsat,r>0,-r+s==0,r+s!=2*r)
check('deSitter',unsat,r>0,p==-r,r+3*p>=0)
check('tension',unsat,n>1,4*(2*n-1)*k==n,Or(k==-3,k==-4))
check('ringDelay',sat,a==1,b==2,c==3,d==4,x==1,y==0,z==0,u==1,(a-c)*(b-d)*(a-d)*(b-c)!=0,(a-c)*(b-d)*(a-d-u)*(b-c)!=(a-c)*(b-d-u)*(a-d)*(b-c))
