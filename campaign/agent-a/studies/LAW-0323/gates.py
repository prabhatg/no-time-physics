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
from itertools import combinations
from find import adj
x,y,z,u,v,w,a,b,c,p,q,h,k,t=Reals('x y z u v w a b c p q h k t')
def flags(name,P,Q,R,want):
    check(name,want,x>=0,y>=0,z>=0,w>=0,x+y+z+w==1,x+y==P,x+z==Q,x==R)
flags('fork',Q(8,9),Q(32,45),Q(32,55),unsat)
flags('forkMassless',Q(8,9),Q(2,3),Q(16,29),unsat)
flags('forkLocal',Q(8,9),Q(32,81),Q(32,91),sat)
flags('thinnedOnce',Q(4,9),Q(16,45),Q(8,55),sat)
check('jump',unsat,a>0,b>0,x>=Q(191,100)*a,y<=Q(1,10)*a*a+Q(336,100)*a*b,x*x<=y,b<Q(21,20)*a)
check('boundA',unsat,x>=100,100*(1+3*x)<92*(1+3*x+x/4))
check('boundB',unsat,x>=100,100*(1+3*x)<99*(4+3*x))
check('boundAA',unsat,x>=100,100*(1+3*x)>86*(1+3*x+x/2))
check('boundAB',unsat,x>=100,4*(1+3*x)>3*(4+4*x))
check('step',unsat,x>0,y>0,z>0,x/y*y/z!=x/z)
check('spectator',sat,x==Q(4,5),y==Q(5,6),x!=y,x*y==Q(2,3))
check('isotropic',unsat,x>=0,y>=0,1+x*x+y*y<1)
check('triple',unsat,(1+Q(1,4))*(1+Q(1,4)+c*c)-c*c/4!=1+Q(1,2)+c*c+Q(1,16))
check('localPast',unsat,x==u,y==v,(x-2*t*y)/2!=(u-2*t*v)/2)
check('dark',unsat,0<x,x<1,x*x>=x)
check('seven',unsat,x>0,1+8*x+10*x*x>=1+8*x+12*x*x+3*x**3)
check('gauge',unsat,x>0,4*x**4+9*x**3+3*x**2<=2*x**3+2*x**2)
check('center',sat,x==-1,x*x==1,x!=1)
check('fringe',unsat,x==4,y==3,(9+2*x)*(9-2*y)==(9+2*y)*(9-2*x))
check('clock',sat,x==1,y==2,x<y,x*2==y)
check('massAlias',sat,x==Q(1,12),y==Q(23,12),(1-x)**2==(1-y)**2,x!=y)
check('ruler',unsat,x>0,y>0,z>0,w>0,x*y==z*w,x*w==z*y,Or(x!=z,y!=w))
check('unbiased',unsat,x==0,x*y!=0)
def data(p,prefix):
    C=adj(p);n=len(C)
    e={(i,j):Bool(prefix+str(i)+str(j)) for i,j in combinations(range(n),2)}
    constraints=[E==bool(C[i,j]) for (i,j),E in e.items()]
    def path(t):return And([e[i,j] for i,j in zip(t,t[1:])])
    def num(seq):return Sum([If(v,1,0) for v in seq])
    count=[num(path(t) for t in combinations(range(n),s)) for s in range(2,n+1)]
    return constraints,count,e,num(path((0,i,n-1)) for i in range(1,n-1))
A,U,E,_=data([2,5,3,0,4,1],'L')
B,V,F,Y=data([2,5,4,0,1,3],'R')
X=Sum([If(And(E[0,i],E[i,4]),1,0) for i in range(1,4)])
check('chainMatrix',sat,*A,*B,*[a==b for a,b in zip(U,V)],E[0,4],F[0,5],X==1,Y==0,12-X!=12-Y,logic='QF_LIA')
