from pathlib import Path
from z3 import Solver,sat
for file in sorted(Path('smt').glob('*.smt2')):
    s=Solver()
    s.from_file(str(file))
    if s.check()==sat:
        model=s.model()
        assert all(bool(model.eval(a)) for a in s.assertions())
        print(file.stem,*sorted(str(k)+'='+str(model[k]) for k in model if k.arity()==0))
