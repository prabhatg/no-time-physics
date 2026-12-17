"""Future tests of two fitted transfer mixtures, conditional on unchanged pole data."""
import numpy as np
from pathlib import Path
tables=[]
for part in Path('matrix.log').read_text().split('shell ')[1:]:
    a=part.splitlines()
    v=np.array([list(map(float,l.split()[4:])) for l in a[2:]])
    E=v[:,0]
    w=v[:,1]**2*v[:,3]
    # Preserve the physical positive-frequency residue when changing the trace length.
    R=w*np.tanh(6*E)
    row=np.array([w.sum(),(R/np.sinh(12*E)).sum(),
                  *(2*R@np.sin(t*E) for t in [.25,.5,1.,2.])])
    tables.append(row)
    print('shell',a[0][:12].strip(),*(f'{x:.9g}' for x in row))
for i in [0,2]:
    print('absolute differences',i//2,*(f'{x:.9g}' for x in abs(tables[i]-tables[i+1])))
