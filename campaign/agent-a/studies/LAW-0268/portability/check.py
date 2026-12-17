"""Portable parent comparison, preserving both original internal gates."""
from pathlib import Path
import subprocess,sys,math
def compare(a,b):
    assert len(a)==len(b)
    for x,y in zip(a,b):
        x,y=x.split(),y.split()
        assert len(x)==len(y)
        for i,(u,v) in enumerate(zip(x,y)):
            try:r=float(u)
            except ValueError:
                assert v==u
                continue
            t=float(v)
            assert math.isfinite(t)
            if i==len(x)-1 and x[0]=='xi':
                assert 0<=t<2e-5 and abs(t-r)<5e-8
            else:assert math.isclose(t,r,abs_tol=2e-10,rel_tol=2e-7),(u,v)
a=Path('cycle.log').read_text().splitlines()
compare(a,subprocess.check_output([sys.executable,'cycle.py'],text=True).splitlines())
i=next(i for i,k in enumerate(a) if k.startswith('xi '))
for index,value,ok in [(-1,str(float(a[i].split()[-1])*1.02),True),(-1,'2.1e-5',False),(-5,'0',False)]:
    b=a.copy();s=b[i].split();s[index]=value;b[i]=' '.join(s)
    try:compare(a,b)
    except AssertionError:assert not ok
    else:assert ok
print('LAW-0267 cycle diagnostic and mutation controls passed')
