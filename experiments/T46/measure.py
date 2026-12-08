from util import *
from scipy.linalg import expm
import sys
out=Path(sys.argv[1]); rows=[];tests=[];trace=[];summary={};cal=[]
for N in [9,17]:
 for scale in [0,1]:
    H=-scale*hopping()*(np.eye(N,k=1)+np.eye(N,k=-1)); H=H.astype(complex)
    launch=np.eye(N)[:,0]
    for tau in [.125,.5,1.,2.]:
        q=expm(-1j*H*tau); live=launch.copy();unread=launch.copy(); accu=0
        for n in range(1,33):
            unread=q@unread; live=q@live; click=np.linalg.norm(live[1:])**2; accu+=click
            live[1:]=0.;left=abs(live[0])**2
            if n in [1,2,4,8,16,32]:
                rows.append(dict(case=f'{N}:{scale}:{tau}:{n}',occupation=abs(unread[0])**2,no_click=left,first_at_n=click))
                summary[N,scale,tau,n]=rows[-1]
        tests.append((f'first detection closure {N}/{scale}/{tau}',abs(accu+left-1),'<=',1e-11))
    if scale:
        q=expm(-1j*H/8); v=launch.copy();p1=summary[N,scale,1.,1]['occupation']
        for i in range(513):
            t=i/8;trace.append(dict(N=N,t=t,occupation=abs(v[0])**2,exponential=p1**t));v=q@v
        qsmall=expm(-1j*H*.001); delta=1-abs((qsmall@launch)[0])**2
        tests.append((f'quadratic curvature {N}',abs(delta/1e-6-hopping()**2),'<=',2e-7))
        cal.append(dict(N=N,unit_inspection_survival=p1,exposure=1.))
tests.extend([('observation cadence at common time',summary[9,1,.125,16]['no_click']-summary[9,1,1.,2]['no_click'],'>=',.2),
              ('memoryless comparator',max(abs(r['occupation']-r['exponential']) for r in trace),'>=',.02)])
save(out,'unread_trace.csv',trace);save(out,'source_calibration.csv',cal);compare(out,rows,tests)
