"""Keep exact text and allow only small platform differences in four numerical logs."""
import re
import sys
from pathlib import Path
name,ref,got=sys.argv[1:]
r=Path(ref).read_text()
g=Path(got).read_text()
if r==g:sys.exit()
assert name in ('transfer','loop','challenge','score','design'),name
pat=r'(?<![a-zA-Z_])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
assert re.sub(pat,'#',r)==re.sub(pat,'#',g)
xs,ys=[re.findall(pat,q) for q in [r,g]]
assert len(xs)==len(ys)
for a,b in zip(xs,ys):
    if a==b:continue
    x,y=float(a),float(b)
    if name=='challenge' and a in r.splitlines()[1].split():
        tol=.0003
    else:
        tol=5e-8*max(abs(x),1e-9)
    assert abs(x-y)<=tol,(name,a,b,tol)
    print('platform rounding',name,a,b)
