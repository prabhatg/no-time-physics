import numpy as np
from core import write_table, through_density
from instrument import decode
rows=[]
for n in (3,5,8,11):
    vals=decode(through_density(n,0.,.24,"co-driven"),n,"co-driven")
    for k,p in zip(("doublet","three-level","exchange"),(-.21,-.37,.16)):
        d=abs(vals[k]-np.exp(1j*n*p))
        assert d<1e-12
        rows.append((n,k,d))
write_table("controls.csv",["contacts","zero_drive_reading","closed_phase_error"],rows)
