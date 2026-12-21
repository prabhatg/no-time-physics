"""Allow platform roundoff in fitted floating-point logs. Keep labels, seeds and axes exact."""
import sys
from pathlib import Path
ref,new=[Path(p).read_text() for p in sys.argv[1:]]
a,b=ref.split(),new.split()
assert len(a)==len(b)
for x,y in zip(a,b):
    if x==y:continue
    assert '.' in x and '.' in y and abs(float(x)-float(y))<=.0011,(x,y)
print('exact' if ref==new else 'within .0011 absolute',sys.argv[1])
