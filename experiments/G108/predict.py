from util import *
from analytic import ground
import sys
out=Path(sys.argv[1]); rows=[];J=hopping()
for L in (12,20,32):
 for lab,U in attractions().items():
    E,psi=ground(L,J,U); dist=np.minimum(np.arange(L),L-np.arange(L))
    rows.append(dict(case=f'{lab}-{L}',E=E,p_contact=psi[0]**2,mean_hops=np.dot(dist,psi**2)))
save(out,'forecast.csv',rows)
