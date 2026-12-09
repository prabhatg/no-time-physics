"""Observational readout is transcribed from the marginalized published interval."""
from decimal import Decimal as D
import json
from pathlib import Path
def read(key,c,mode,n):
    if mode!='measured':return (3. if mode=='rival' else 0.),{}
    data=json.loads(Path('measurement.json').read_text())
    lo,hi=[D(str(a)) for a in data['interval95_ppm']]
    result={str(p):[str(D(p)-hi),str(D(p)-lo)] for p in [0,3]}
    for p in [0,3]:
        assert (lo<=p<=hi)==(D(result[str(p)][0])<=0<=D(result[str(p)][1]))
    return data['central_ppm'],dict(residual95_ppm=result,later_shared_system_bounds_ppm=data['later_abs_bounds'],independent_systems=1)
