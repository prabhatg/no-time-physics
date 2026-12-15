"""Parent periodic determinant scan. Observational association, no flow or intervention."""
import sys
from pathlib import Path
import numpy as np
data=Path(sys.argv[1])
print('x Q Zforce Ztwist density rho32(h,defect) rho32(force difference,defect)')
for m in ['.0668','.08','.10652','.14','.17','.2','.215','.23']:
    x=np.vstack([np.loadtxt(data/f'e{i}{m}')[256:] for i in [0,1]])
    q=4*np.pi*(1/(np.cosh(8*np.arcsinh(float(m)/2))-1)+.04229090343)
    b=x.reshape(32,32,-1).mean(1)
    def compare(y):
        return np.corrcoef(b[:,5],y)[0,1] if np.any(b[:,5]) else np.nan
    a=x.mean(0)
    print(m,*('%.7g'%v for v in [q,q*np.log(a[17]/a[18])/(16*np.pi*.0296875),q/(4*np.pi*a[6]),a[5],compare(b[:,6]),compare(b[:,17]-b[:,18])]))
