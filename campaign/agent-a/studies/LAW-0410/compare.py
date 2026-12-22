import math,re,sys
from pathlib import Path
a,b=sys.argv[1:]
num=re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[Ee][-+]?\d+)?")
for l,r in zip(Path(a).read_text().splitlines(),Path(b).read_text().splitlines(),strict=True):
    if l==r:continue
    assert num.sub('#',l).split()==num.sub('#',r).split(),(l,r)
    for x,y in zip(num.findall(l),num.findall(r),strict=True):
        assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=2e-13),(l,r)
