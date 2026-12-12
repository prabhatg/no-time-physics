import sys
import numpy as np
from reference import reference
out={}
for a,b in ((5,3),(6,4),(7,5)):
    for h in range(3):
        for k,v in reference(a,b,h).items():
            out[f'{a}{b}{h}_{k}']=v
np.savez_compressed(sys.argv[1],**out)
