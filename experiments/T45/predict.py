from util import *
from analytic import ground
from scipy.linalg import eigh
import sys
out=Path(sys.argv[1]);L=32;J=hopping();U=attractions()
bands={r['material']:float(r['E']) for r in read('G108_measurement.csv')}
_,va=ground(L,J,U['A']);rows=[]
for lab in ['A','B','C']:
    delta=.4 if lab!='A' else 0.; _,vb=ground(L,J,U[lab]); gap=bands[lab]+delta-bands['A']
    kinetic=-4*J*np.cos(2*np.pi*np.arange(L)/L)
    ev,V=eigh(np.diag(kinetic)-np.full((L,L),U[lab]/L))
    incoming=np.fft.fft(va,norm='ortho')
    weights=abs(V.T@incoming)**2
    for prep in ['assembled','vertical']:
        for t in [0,.25,1,2,3,5,8]:
            f=np.vdot(va,vb)*np.exp(-1j*gap*t) if prep=='assembled' else np.dot(weights,np.exp(-1j*(ev+delta-bands['A'])*t))
            rows.append(dict(case=f'{lab}:{prep}:{t}',p_x=(1+f.real)/2,p_y=(1+f.imag)/2,contrast=abs(f)))
save(out,'forecast.csv',rows)
