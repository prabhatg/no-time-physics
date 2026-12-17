"""Compare ordered tokens, with no tolerance for decisions or integer fields."""
import math, re, sys
from pathlib import Path
number=re.compile(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?')
def check(a,b,old=False):
    left,right=a.splitlines(),b.splitlines()
    assert len(left)==len(right),(len(left),len(right))
    for n,(u,v) in enumerate(zip(left,right),1):
        A,B=u.split(),v.split()
        assert len(A)==len(B),(n,u,v)
        for i,(x,y) in enumerate(zip(A,B)):
            if x==y: continue
            assert number.fullmatch(x) and number.fullmatch(y),(n,x,y)
            assert not (re.fullmatch(r'[+-]?\d+',x) and re.fullmatch(r'[+-]?\d+',y)),(n,x,y)
            atol=1e-8 if old and i and A[i-1]=='relerr' else 1e-12 if old or 'dchi' in u else 0.
            assert math.isclose(float(x),float(y),rel_tol=5e-5 if old else 1e-6,abs_tol=atol),(n,x,y)
if __name__=='__main__':
    if sys.argv[1]=='test':
        for name in ['range','shares']:
            a,b=Path('lab/'+name+'-drift.txt').read_text().split('===\n')
            check(a,b,True)
            print(name,len(a.splitlines()),'changed lines accepted')
        for a,b in [('1 sat','1 unsat'),('True','False'),('2','3'),('1.0','1.01'),('1','nan')]:
            try:check(a,b,True)
            except AssertionError:continue
            raise ValueError(b)
        print('negative comparisons rejected')
    else:check(Path(sys.argv[1]).read_text(),sys.stdin.read(),'old' in sys.argv)
