"""Read independently computed acoustic determinants after their local checks."""
import numpy as np
import bubble as b
from pathlib import Path
d=Path(__file__).resolve().parent/'induced'
ph={float(z[1]):float(z[-1]) for z in (line.split() for line in (d/'acoustic.log').read_text().splitlines()) if z and z[0]=='56'}
pc={float(z[1]):float(z[-1]) for z in (line.split() for line in (d/'jet.log').read_text().splitlines()) if z and z[0]=='m' and z[3]=='2'}
b.setup(48)
print('m Z_gamma B0 B0-24Z diffRatio kappaLocked matchedMass/E0 vTiltKappa vTiltBare photonShiftEstimate')
for m in b.masses:
    e=2*np.arcsinh(m)
    d0=b.pair(m,0,1)
    B=b.bubble(d0,0)
    zz=ph[m]
    rem=B-24*zz
    if m==.1:const=rem+b.kap;ratio=np.nan
    else:ratio=(B-last)/(zz-prev)
    last,prev=B,zz
    lock=24*zz+const
    r=b.pole(d0,lock,1.999*e)[0]/e
    # Same coefficient of the spatial perturbation, at P/E0 = 1
    t=b.pair(m,0,1,.125);u=b.pair(m,e,1,.125)
    def velocity(inv):
        M=b.pole(t,inv,1.999*e)[0]
        E=b.pole(u,inv,2.24*e)[0]
        return np.sqrt(E**2-M**2)/e
    va=velocity(b.bubble(t,0)+b.kap)
    vb=velocity(B+b.kap)
    print(' '.join('%.10g'%x for x in (m,zz,B,rem,ratio,lock-B,r,va,vb,.5*pc[m]*e*e)))
    assert 0<r<2 and rem>0 and np.isnan(vb)
print('constant offset %.10f'%const)
