"""Exploratory continuum refinement after the primary score. Endpoints keep v=0.6."""
import sys
from common import write_rows
from measure import T58
rows=[]
for factor in (1,2,4,8):
    for original in (.2,.65):
        rate,raw=T58(original/factor,24)
        rows.append(dict(factor=factor,base_coin=original,coin=original/factor,
                         rate=rate,lorentz_error=rate-.8,phase=raw['phase']))
write_rows(sys.argv[1],rows)
