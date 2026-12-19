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
check('sameParity',unsat,p*p==1,p==q,p*a==-a*q,a!=0)
check('oppositeTie',sat,p==1,q==-1,p*a==-a*q,a==1,x==y)
check('commuting',sat,x==y,g>0,g*x==g*y,a!=0)
check('finiteLoss',unsat,w>=0,v>=0,k+w*x*x+v*y*y<k)
check('cycle',unsat,w>=0,v>=0,4*w*x*x*y*y+4*v*a*a*b*b<0)
check('frozen',unsat,g>0,a>0,k>0,x==0,k+x*g*a<=0)
check('hiddenSupport',sat,k==-1,s==2,k+s>0)
check('dummy',unsat,(s+x)-(s+y)!=x-y)
check('meter',sat,p==1,q==2,x==2,y==1,p*x==q*y,p!=q)
check('rod',sat,d==1,r==2,x==2,y==1,x*d==y*r,x!=y)
check('independentRuler',unsat,d>0,d*x==d*y,x!=y)
check('properTick',unsat,a>0,t*a==s*a,s!=t)
check('growing',sat,m==1,k==-1,a==1,d==1,x>0,(m*x+k)*(x+d)+a*x==0)
check('noGrowth',unsat,m>0,k>=0,a>=0,d>0,x>0,(m*x+k)*(x+d)+a*x==0)
check('positivePair',unsat,g>0,k>0,d>0,x>0,x*x+(k+d)*x+g*d==0)
check('localization',sat,a+b==x+y,a-b!=x-y,a==1,b==1,x==2,y==0)
check('uniform',unsat,a+b==x+y,t*(a+b)!=t*(x+y))
check('detuning',unsat,g>0,d>=g,r*r==g*g+d*d,2*g*g>r*r)
check('bridge',unsat,g>0,a*a==2*g*g,r*r==a*a+d*d,a**4>r**4)
check('bias',sat,g==1,d==4,r*r==2*g*g+d*d,100*4*g**4<2*r**4)
check('darkFreeze',sat,u==2,a==3,d==3,k*5==2,a*k<u,(a+d)*k>u)
check('spectator',unsat,u>0,v>0,d>0,a*v==u,b*(v+d)==u,b>=a)
check('interference',sat,x==1,y==-1,(x+y)**2==0,x*x+y*y>0)
check('cross',unsat,(a+b)**2-(a-b)**2!=4*a*b)
check('adjacentShell',unsat,x>0,y==0,z==y-x,z>=0)
check('varianceCompetition',sat,v==1,w==8,t==8,t*v==w)
check('reservoir',sat,a>0,b<0,a+b>=0,b==-1,a==2)
check('energy',unsat,u+v+w==0,u<0,w==0,v<=0)
check('commutator',unsat,a>=0,b>=0,m>0,b*m>=a,a*a>b*b*m*m)
check('window',sat,k<0,w>0,k+w>0,a==0,b==1,k+a*a*w<0,k+b*b*w>0)
