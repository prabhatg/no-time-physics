"""Keep exact text and allow only small platform differences in selected numerical logs."""
import re
import sys
from pathlib import Path
name,ref,got=sys.argv[1:]
r=Path(ref).read_text()
g=Path(got).read_text()
if r==g:sys.exit()
assert name in ('transfer','physnum415','score'),name
pat=r'(?<![a-zA-Z_])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
assert re.sub(pat,'#',r)==re.sub(pat,'#',g)
xs,ys=[re.findall(pat,q) for q in [r,g]]
assert len(xs)==len(ys)
for a,b in zip(xs,ys):
    if a==b:continue
    x,y=float(a),float(b)
    tol=1e-6*max(abs(x),1e-10)
    assert abs(x-y)<=tol,(name,a,b,tol)
    print('platform rounding',name,a,b)
