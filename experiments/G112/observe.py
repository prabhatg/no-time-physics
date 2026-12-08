from common import load,read,write,check,paired_plot
from matrices import I,Y,matrices
import sys,numpy as np
from scipy.linalg import block_diag
def run(out):
    p=load(); lut=matrices(); splitter=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),I)
    rows=[]; summ=[];tests=[]
    for name,word,d in p['rows']:
        for state in p['states']:
            residual=I/2 if state=='mixed' else (I+Y)/2
            freq=[]; total=0.; weights=0.; stamp=0
            for k in range(1,p['passes']+1):
                pulse=splitter@block_diag(residual,np.zeros((2,2)))@splitter.T
                for c in word:
                    g=block_diag(I,lut[c]); pulse=g@pulse@g.conj().T
                projected=splitter.T@pulse@splitter
                # The complementary port remains a physical mixed quantum state for the next pass.
                gain=float(np.trace(projected[:2,:2]).real);residual=projected[2:,2:].copy()
                survival=float(np.trace(residual).real)
                for _ in range(d):stamp+=1
                total+=gain;weights+=gain*stamp;freq.append(gain)
                rows.append(dict(case=name,state=state,k=str(k),stamp=stamp,reference_stamp=d,first=gain,survival=survival))
                tests.append((f'{name} {state} all launches {k}',abs(total+survival-1),'<=',1e-10))
            unconditional='infinite' if freq[0]<1e-12 else d/freq[0]
            summ.append(dict(case=name,state=state,d=d,first_pass=freq[0],limiting_mean_from_stationary_hazard=unconditional,
                             mean_given_window=weights/total if total>1e-12 else 'undefined',capped_mean=weights+survival*(stamp+d),no_click=survival))
    by={r['case']:r for r in summ if r['state']=='mixed'}
    tests += [('equal ideal means',abs(by['long_direct']['limiting_mean_from_stationary_hazard']-by['short_half']['limiting_mean_from_stationary_hazard']),'<=',1e-10),
              ('different earliest stamps',abs(by['long_direct']['d']-by['short_half']['d']),'>=',12),
              ('half-return',abs(by['short_half']['first_pass']-.5),'<=',1e-10),('dark never detected',abs(by['dark']['no_click']-1),'<=',1e-10)]
    write(out,'observations.csv',rows);write(out,'first_arrival_summary.csv',summ)
    check(out,rows,read('forecast.csv'),['stamp','reference_stamp','first','survival'],tests)
    paired_plot(out,'Two different flight structures with a 24-tick mean','First-detection probability per launch, uncensored at displayed time',
                [(f'tick {n}',sum(r['first'] for r in rows if r['case']=='long_direct' and r['state']=='mixed' and r['stamp']==n),sum(r['first'] for r in rows if r['case']=='short_half' and r['state']=='mixed' and r['stamp']==n)) for n in (12,24,36,48,60,72)],['Direct 24-tick passage','12-tick passage with feedback'])
if __name__=='__main__':run(sys.argv[1])
