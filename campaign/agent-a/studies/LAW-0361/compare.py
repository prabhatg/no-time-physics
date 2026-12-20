from pathlib import Path
import math,re,sys
def parts(s):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',s)
for f in sorted(Path('.').iterdir()):
    if f.suffix not in ('.log','.dat','.svg') or f.name=='Transport.log': continue
    g=Path(sys.argv[1])/f
    if f.read_bytes()==g.read_bytes(): print(f,'exact');continue
    assert f.name not in ('gates.log','transport.svg')
    for i,(l,r) in enumerate(zip(f.open(),g.open(),strict=True)):
        if l==r:continue
        for a,b in zip(parts(l),parts(r),strict=True):
            if a==b: continue
            assert math.isclose(float(a),float(b),rel_tol=2e-6,abs_tol=2e-10),(f,i,a,b)
    print(f,'within tolerance')
