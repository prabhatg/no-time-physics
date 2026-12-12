"""Forecast the rank and optimum two-line absorber probabilities."""
from pathlib import Path
import numpy as np
import sys,json
from forecast import port
rows=[]
for width in (3,5,7,9):
    u,f,theta=port(width,2,2,64)
    weights=[]
    last=-1.
    for freq,prob in zip(f,abs(u)**2):
        if freq-last>1e-10:
            weights.append(0.)
            last=freq
        weights[-1]+=float(prob)
    rows.append(dict(width=width,lines=len(weights),ceiling=sum(sorted(weights)[-2:])/sum(weights)))
Path(sys.argv[1]).write_text(json.dumps(rows,indent=2)+'\n')
