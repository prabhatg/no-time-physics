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
check('pairOnly',unsat,
    (x+y+z+a+b+c+d)-(x+y+a)-(y+z+b)-(x+z+c)+x+y+z!=d)
check('threeContact',sat,d>0, x==1,y==2,z==3,d==2)
check('sharedBit',sat,x==1,y==2,z==3,a==1,b==2,c==4,d==8,
    (1+a)*(1+c)**3!=(1+b)**3*(1+d))
check('biasCurvature',unsat,(x+a+b)-2*(y+a+2*b)+(z+a+3*b)!=x-2*y+z)
check('positiveGround',unsat,a>0,b>0,c>0,s>0,d>=0,s*(a+b+c)+d*(a*b+a*c+b*c)<=0)
check('flatSign',unsat,a>0,b>a,s>0,(a-b)**3*s**4*(a+b)>=0)
check('weakSign',unsat,a==Q(1,3),b==1,d==3,s==1,s*s>=d*d*a*b)
check('strongSign',unsat,a==Q(1,3),b==1,d==3,s==2,s*s<=d*d*a*b)
check('finiteTwo',unsat,x!=0,y!=0,a*x+b*y==0,a*x*x+b*y*y==0,a+b!=0)
check('finiteOneZero',sat,x==-1,y==1,a==b,a>0,a*x+b*y==0,a+b!=0)
check('clockTwin',sat,x>0,t>0,x*t*t==1,y>0,v>0,y*v*v==1,x!=y,t!=v)
check('rulerTwin',sat,x>0,a>0,b>0,x*a==1,y*b==1,x!=y,a!=b)
check('pole',sat,a==9,d==Q(-9,16),s==Q(-1,16),d-a*s==0)
check('noFinitePole',unsat,x>0,d==Q(-9,16),s==Q(-1,16),x*(d-9*s)**2==1)
check('regularizer',unsat,d>0,x*x+d*d<=0)
check('universalRepair',sat,x==Q(1,4),a==32+64*x,a==48,x+Q(1,2)-a/64==0)
check('massHorizon',sat,a==10,b==1,t==10,u==1,a*u==b*t,a!=b)
check('inertiaMass',unsat,x>0,t>0,y>0,v>0,x*t*t==1,x==y,y*v*v==1,t!=v)
check('dose',unsat,x>0,y>0,s>0,t>0,s*x==t*x,s*y!=t*y)
check('energyBias',sat,x==5,y==4,z==3,t==2,x*z**3!=t*y**3)
check('reference',unsat,x>0,y>0,a>0,b>0, (x*a)*(y*b)!=(x*b)*(y*a))
check('darkScale',unsat,a>0,b>0,a**11==b**11,a!=b)
check('zeromode',sat,x==1,y==2,x!=y, x**2*y==2)
# Enumerate connected permutation records with fixed interval and directed degree profiles.
# Pair unknowns choose two records. Determinants are exact FLINT data, not abstract SMT axioms.
from order import exact
from itertools import permutations
import numpy as np
from collections import defaultdict
for n in (4,5,6):
    rows=defaultdict(dict)
    for perm in permutations(range(n)):
        if any(min(perm[:j])==n-j for j in range(1,n)):continue
        A=np.triu(np.less.outer(perm,perm),1).astype(int);H=A@A;E=A*(H==0)
        key=(tuple(sorted(H[A>0])),tuple(sorted(zip(E.sum(0),E.sum(1)))))
        det=abs(exact(perm)[0]);rows[key].setdefault(det,int(''.join(map(str,perm))))
    i,j,k,l,h=Ints('i j k l h')
    tab=lambda u,v: Or(*[And(h==key,u==w,v==val) for key,ds in enumerate(rows.values()) for val,w in ds.items()])
    check('matched'+str(n),sat if n>=5 else unsat,tab(i,k),tab(j,l),k<l,logic='QF_LIA')
