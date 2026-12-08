from direct import prepare
from util import *
import sys
out=Path(sys.argv[1]); rows=[]; raw=[]; tests=[]; J=hopping();R={}
for L in (12,20,32):
 prev=0
 for lab,U in attractions().items():
    E,psi=prepare(L,J,U); probs=abs(psi)**2
    counts={}
    for d,p in enumerate(probs):
        distance=min(d,L-d); counts[distance]=counts.get(distance,0.)+p
    mean=sum(d*p for d,p in counts.items())
    rows.append(dict(case=f'{lab}-{L}',E=E,p_contact=counts[0],mean_hops=mean))
    R[lab,L]=rows[-1]
    for dist,p in sorted(counts.items()):raw.append(dict(material=lab,L=L,hop_distance=dist,probability=p))
    tests.extend([(f'{lab}:{L} normalization',abs(sum(counts.values())-1),'<=',1e-12),(f'{lab}:{L} localized trend',counts[0]-prev,'>=',0)])
    prev=counts[0]
    if lab=='free':tests.append((f'free:{L} length calibration',abs(mean-L/4),'<=',1e-10))
    elif L==32:tests.append((f'{lab} finite ring energy refinement',abs(E+np.hypot(U,4*J)),'<=',1e-6))
tests.append(('offset-free rival contact error',R['B',32]['p_contact']-1/32,'>=',.3))
save(out,'separations.csv',raw);save(out,'bound_calibration.csv',[dict(material=lab,E=R[lab,32]['E'],p_contact=R[lab,32]['p_contact'],mean_hops=R[lab,32]['mean_hops']) for lab in attractions()]);compare(out,rows,tests)
