from util import *
from analytic import ground
import sys
out=Path(sys.argv[1]);L=32;J=hopping(); rests={r['material']:float(r['E']) for r in read('G108_measurement.csv')}; rows=[]
for lab,U in attractions().items():
 for m in [0,1,-1,2,-2,4,-4]:
    K=4*np.pi*m/L; h=1e-5
    E,psi=ground(L,J,U,K)
    velocity=(ground(L,J,U,K+h)[0]-ground(L,J,U,K-h)[0])/(2*h)
    rows.append(dict(case=f'{lab}:{m}',energy_change=E-rests[lab],center_velocity=velocity,contact=abs(psi[0])**2))
save(out,'forecast.csv',rows)
