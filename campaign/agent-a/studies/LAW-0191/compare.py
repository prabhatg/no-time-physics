"""Check diagnostics with rounding slack. Counts and gate labels must agree."""
from pathlib import Path
import math,re,sys
pattern=re.compile(r'(?<![a-zA-Z0-9_])[-+]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+)(?:e[-+]?\d+)?',re.I)
def split(f):
    s=Path(f).read_text()
    def numeric(k):
        return '.' in k or 'e' in k.lower()
    return pattern.sub(lambda m:'#' if numeric(m[0]) else m[0],s),[float(t) for t in pattern.findall(s) if numeric(t)]
a,b=map(split,sys.argv[1:])
assert a[0]==b[0] and len(a[1])==len(b[1]),sys.argv[1]
for i,(x,y) in enumerate(zip(a[1],b[1])):
    assert math.isclose(x,y,rel_tol=2e-6,abs_tol=1e-8),(sys.argv[1],i,x,y)
