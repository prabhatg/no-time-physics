from test import *
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'heavy'))
from rate import gstar
matched={}
for line in Path('../transport/solve.log').read_text().splitlines()[1:]:
    if not line.strip():continue
    h,b,j,mode,wi,*rest=line.split()
    if h not in ('True','False') or len(rest)!=13:continue
    n90,t90,T90,n,s,t,v,r,a1,w,T,gam,tau=map(float,rest)
    if not v:
        print('no visible entropy',h,b,j,mode)
        continue
    hy=h=='True'
    ma=.003771204 if hy else a
    g,gs=gstar(T,hy)
    gd=124.524926 if hy else 116.540329
    if gam>1:
        # Continue a thermal bath through the estimated decoupling threshold
        ge=(gs+1)*gd/(gd+1)
        ratio=10.75/gd
    else:
        # Release Bose-equivalent spectrum, no equilibrium inference
        ge=gs
        ratio=10.75/gs*(g*a1/v)**.75
    dn=4/7*ratio**(4/3)
    om=ma*s0/rhoc*.2776566*ratio/10.75
    s_vis=log(2)/12+s+.25*log(v)-log(g/g0)/4+log(ge/g0)/3
    pred=pivot(s_vis) if s_vis-.0874414>x[0] else (33.0203971-s_vis,)
    show(h+' '+b+' '+j+' '+mode+' '+wi+' V DN omega s N power tilt running theta',v,dn,om,s_vis,*pred)
    if b=='0.01' and wi=='0.2581' and j=='1.0' and mode in ['vac','hot']:
        N,A,ns,run,th=pred
        assert (th*1.50*.001508)**2/(A*1e-9)<.038
        dm=np.logaddexp(*[-.5*(om+v*.12)**2/(.012**2+.0012**2) for v in [0.,.001508]])-log(2)
        L=-.5*((ns-.9641)/.0044)**2-.5*((run+.0045)/.0067)**2+dm-.5*(dn/.113)**2
        matched[h,mode]=[L,L-.5*((np.log(A*10)-3.047)/.015)**2]
assert len(matched)==4
lnhot,lnvac=[logsumexp([matched[h,m] for h in ('True','False')],axis=0)-log(2) for m in ('hot','vac')]
show('matched_hot_vac_BF with_optional_amplitude',*np.exp(lnhot-lnvac))
