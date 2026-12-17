"""Hashes lock numerical results, with tolerance for cross-platform replay."""
from pathlib import Path
import math,sys
for a,b in zip(Path(sys.argv[1]).read_text().splitlines(),sys.stdin.read().splitlines(),strict=True):
    for j,(x,y) in enumerate(zip(a.split(),b.split(),strict=True)):
        if x==y:continue
        tol,absolute=5.e-5,1.e-13
        if a.startswith(('step_','width_temperature','single_source','delta_logp')):
            tol=.01
        if a.startswith('eligible'):
            if j<7:assert x==y
            absolute=.001
        if a[0].isdigit() or a.startswith(('profile','pulse_','compact','logistic','offset_')):
            if j in (3,4):tol=.002
            if a[0].isdigit() and j in [8,9,16,17]:absolute=.0002
            if a[0].isdigit() and j in [7,11,12,15,19,20]:absolute=1e-10
            if a[0].isdigit() and j in [10,18,21]:absolute=1e-5
            if a.startswith('compact'):tol=.002
        assert math.isclose(float(x),float(y),rel_tol=tol,abs_tol=absolute),(a,b)
