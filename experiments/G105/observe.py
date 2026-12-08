"""Independent nodal solver, local clock and light receipts, and weighted paired sampling."""
from common import read,inputs,table,bars,checked
from collections import defaultdict
from itertools import product
import numpy as np,sys,math

def run(out):
    cfg=inputs(); n=cfg['ends'][1]+1; reps=cfg['launches_per_train']
    fit=read('G95_fitted.csv')[0]
    from fractions import Fraction
    beta=float(Fraction(fit['beta'])); anom=int(fit['A_period']); bnom=int(fit['B_period'])
    ledger=read('T32_source_ledger.csv')
    reference={(r['case'],int(r['receiver'])):r for r in read('G96_measurements.csv')}
    forecasts={(r['case'],int(r['b']),int(r['r']),r['model']):r for r in read('forecast.csv')}
    scores=[]; summary=[]; stamps=[]
    lap=2*np.eye(n-2)-np.eye(n-2,k=1)-np.eye(n-2,k=-1)
    def channels(source,b,r):
        phi=np.zeros(n); phi[1:-1]=np.linalg.solve(lap,source[1:-1]); delay=1+beta*phi
        # One B period comprises bnom local stages. Both light directions cross each half-link.
        period=sum(delay[b] for _ in range(bnom))/anom
        pos=list(range(r))+list(range(r,0,-1))
        steps=[1]*r+[-1]*r
        echo=sum((delay[x]+delay[x+dx])*cfg['fronts_per_tile']/2 for x,dx in zip(pos,steps))/anom
        # Integer boundary stamps, prior and last event of a repeated stationary train.
        # The next train starts on the preceding return (periodic stationary intervals).
        times=np.cumsum(np.tile([period,echo],(reps,1)),axis=0)[-1]
        ticks=np.floor(times+1e-7).astype(int)
        return period,echo,int(ticks[0]),int(ticks[1])
    cuts={}
    for case in dict.fromkeys(k['case'] for k in ledger):
        rr=[q for q in ledger if q['case']==case]
        before=np.zeros(n); after=np.zeros(n)
        for q in rr:
            i=int(q['site']); before[i]=float(q['energy_before']); after[i]=float(q['energy_after'])
        total=before.sum()
        cases=[]
        for loc in np.where(after>0)[0]:
            point=np.zeros(n); point[loc]=total
            cases.append((int(loc),after[loc]/after.sum(),point))
        for b,r in cfg['pairs']:
            base_period,base_echo,*_=channels(before,b,r)
            source_regs=[(s,w,*channels(v,b,r)) for s,w,v in cases]
            for s,w,p,e,pt,et in source_regs:
                stamps.append(dict(case=case,b=b,r=r,site=s,weight=format(w,'.15g'),period_ticks=pt,echo_ticks=et,periods=reps))
                for tag,measured,tick in [('period',p,pt),('echo',e,et)]:
                    scores.append((f'{case}:{b}:{r}:{s}:{tag} counter error',abs(measured-tick/reps),'<=',1/reps+1e-10))
            mp,me,*_=channels(after,b,r)
            for model in ['shared','independent','mean']:
                if model=='shared':
                    triples=[(w,p,e) for s,w,p,e,pt,et in source_regs]
                elif model=='independent':
                    triples=[(x[1]*y[1],x[2],y[3]) for x,y in product(source_regs,repeat=2)]
                else: triples=[(1,mp,me)]
                weights,P,E=np.array(triples).T
                Pm=np.dot(weights,P); Em=np.dot(weights,E)
                pc=P-Pm; ec=E-Em
                values=dict(period_change=Pm-base_period,echo_change=Em-base_echo,
                            period_variance=np.dot(weights,pc*pc),echo_variance=np.dot(weights,ec*ec),
                            cov=np.dot(weights,pc*ec),mean_ratio_minus_one=np.dot(weights,base_period/P-1),
                            pooled_ratio_minus_one=base_period/Pm-1)
                expected=forecasts.pop((case,b,r,model))
                for k,v in values.items():
                    scores.append((f'{case} {b}/{r} {model} {k}',abs(float(expected[k])-v),'<=',1e-10))
                scores.append((f'{case} {b}/{r} {model} G96 optical mean',abs(values['echo_change']-float(reference[case,r]['continuous_radar_change'])),'<=',1e-10))
                scores.append((f'{case} {b}/{r} {model} G96 clock mean',abs(values['period_change']-float(reference[case,b]['continuous_B_interval_change'])),'<=',1e-10))
                if model=='shared':
                    cuts[case,b,r]=values['cov']
                summary.append(dict(case=case,b=b,r=r,model=model,**{k:format(v,'.14g') for k,v in values.items()}))
    assert not forecasts
    scores.extend([('normal simultaneously detectable',max(abs(c) for (case,b,r),c in cuts.items() if case=='normal'),'>=',.001),('grounded or immobile',max(abs(c) for (case,b,r),c in cuts.items() if b==12 or case=='cut'),'<=',1e-10)])
    table(out,'observations.csv',summary); table(out,'branch_stamps.csv',stamps);checked(out,scores)
    bars(out,'Clock and radar covariance for the same source preparation','Boundary-clock ticks squared (normal source settings)',[(str(b)+' / '+str(r),cov) for (case,b,r),cov in cuts.items() if case=='normal'])
if __name__=='__main__': run(sys.argv[1])
