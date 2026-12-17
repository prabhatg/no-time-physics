"""Small differences of large calibration integrals need an additive error budget."""
from pathlib import Path
import sys,math
def check(x,y):
    A=x.splitlines()
    B=y.splitlines()
    assert len(A)==len(B)
    for n,(a,b) in enumerate(zip(A,B),1):
        old,new=a.split(),b.split()
        assert len(old)==len(new)
        for j,(x,y) in enumerate(zip(old,new)):
            if x==y: continue
            # All continuous fit outputs, except integer grid labels and decisions
            near=(a.startswith('width logBF') and j in (5,6)) or ('dchi' in a and j in (6,7))
            assert not (x.lstrip('-').isdigit() and y.lstrip('-').isdigit()), (n,x,y)
            assert math.isfinite(float(y))
            assert math.isclose(float(x),float(y),rel_tol=1.e-6,abs_tol=1.e-10 if near else 0.),(n,x,y,j)
if __name__=='__main__':
    a=Path('carry/fit.log').read_text()
    check(a,Path('fit518.log').read_text())
    check(a,sys.stdin.read())
    for b in [a.replace('True','False'),a.replace('7.1741738e-08','8.2e-08'),a.replace('95','94',1)]:
        try:check(a,b)
        except (AssertionError,ValueError):continue
        raise AssertionError('missed control')
    print('fit and B 1.18.1 log agree, three mutations rejected')
