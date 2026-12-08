from util import *
from direct import block,prepare
from scipy.sparse.linalg import expm_multiply
import sys
out=Path(sys.argv[1]); L=32; J=hopping(); U=attractions(); E_A,va=prepare(L,J,U['A']); A=block(L,J,U['A'])
rows=[]; tests=[]; summary=[]; records={}; bench=[]
for lab in ['A','B','C']:
    delta=.4 if lab!='A' else 0.; energy,vb=prepare(L,J,U[lab]);B=block(L,J,U[lab])+delta*np.eye(L)
    for prep in ['assembled','vertical']:
        for t in [0,.25,1,2,3,5,8]:
            u=expm_multiply(-1j*t*A,va)/np.sqrt(2);v=expm_multiply(-1j*t*B,vb if prep=='assembled' else va)/np.sqrt(2)
            px=np.linalg.norm((u+v)/np.sqrt(2))**2;py=np.linalg.norm((u-1j*v)/np.sqrt(2))**2
            contrast=np.hypot(2*px-1,2*py-1)
            rows.append(dict(case=f'{lab}:{prep}:{t}',p_x=px,p_y=py,contrast=contrast))
            records[lab,prep,t]=(px,py);tests.append((f'launch normalization {lab} {prep} {t}',abs(np.vdot(u,u)+np.vdot(v,v)-1),'<=',1e-12))
            summary.append(dict(material=lab,preparation=prep,t=t,bare_px=(1+np.cos(delta*t))/2,bare_py=(1-np.sin(delta*t))/2))
    measured=records[lab,'assembled',.25]; slope=-np.arctan2(2*measured[1]-1,2*measured[0]-1)/.25
    bench.append(dict(material=lab,gap=slope,initial_contrast=np.hypot(*[2*z-1 for z in records[lab,'assembled',0]])))
    tests.append((f'phase inferred gap {lab}',abs(slope-(energy+delta-E_A)),'<=',1e-10))
tests.extend([('bare clock misses changed binding',max(abs(rows[i]['p_y']-r['bare_py']) for i,r in enumerate(summary)), '>=',.25),
              ('quench vs assembled analyzer',max(abs(records[lab,'assembled',t][i]-records[lab,'vertical',t][i]) for lab in U if lab!='free' for t in [1,2,3,5,8] for i in [0,1]),'>=',.02),
              ('identical material constant fringe',max(abs(row['p_x']-1) for row in rows if row['case'].startswith('A:')),'<=',1e-12)])
save(out,'bare_rival.csv',summary);save(out,'phase_calibration.csv',bench);compare(out,rows,tests)
