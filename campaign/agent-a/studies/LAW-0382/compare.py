"""Only for unpinned python-flint. Keep each enclosure and compare for intersection."""
import re,sys
from pathlib import Path
from decimal import Decimal,localcontext
pat=r'\[((?:[+-]?[.0-9]+(?:e[+-]?[0-9]+)? )?)\+/- ([.0-9]+(?:e[+-]?[0-9]+)?)\]'
def parse(p):
    t=Path(p).read_text()
    return re.sub(pat,'@',t),[(Decimal(x or 0),Decimal(y)) for x,y in re.findall(pat,t)]
a,x=parse(sys.argv[1]); b,y=parse(sys.argv[2])
assert a==b and len(x)==len(y)
with localcontext() as c:
    c.prec=256
    for (m,r),(n,s) in zip(x,y):
        assert abs(m-n)<=r+s,(m,r,n,s)
print('overlap',sys.argv[1])
