"""Reduce the parent LAW-0270 spectra, retaining all moments used in score.py."""
from pathlib import Path
import numpy as np
import sys
print('# source spectral_energy radial radial_number radial_trace radial_zero')
for name in ('base640','base1600','fine640','fine1600'):
    p,u,r,_=np.loadtxt(Path(sys.argv[1])/(name+'.dat')).T
    assert p[0]==0 and min(p[1:])>0
    print(name,*['%.15g'%x for x in [sum(r+u),sum(r),sum(r/np.sqrt(1+p*p)),sum(r/(1+p*p)),r[0]]])
