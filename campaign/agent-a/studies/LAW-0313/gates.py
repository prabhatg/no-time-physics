from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=10000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    else:assert f.read_text()==s.to_smt2()
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in args)
        print('witness',name,*sorted(str(k)+'='+str(m[k]) for k in m if not k.arity()))
a,b,c,d,k,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d k p q r s t u v w x y z')
