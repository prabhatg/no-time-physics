"""Covariant two-rail detection, adjacent-level coherence of the amplitude reference."""
from base import *
def forecast():
    c=config();r=[x for x in read('T32_source_ledger.csv') if x['case']=='normal']
    donor=float(r[0]['energy_after'])/sum(float(x['energy_after']) for x in r);out=[]
    for N in c['sizes']:
        for ref in c['refs']:
            raw=[math.sin(math.pi*(i+1)/(N+2)) if ref=='sine' else 1. for i in range(N+1)]
            norm=math.sqrt(sum(x*x for x in raw)); a=[x/norm for x in raw]
            overlap=0 if ref=='mixed' else sum(x*y for x,y in zip(a,a[1:]))
            for k,p in zip(c['p_cases'],[.5,donor]):
                supported=1-p*a[0]**2-(1-p)*a[-1]**2
                for phi in c['phases']:
                    bright=.5+math.sqrt(p*(1-p))*overlap*math.cos(math.pi*phi)
                    # For the unpaired low edge the signal remains zero; at the high edge it remains one.
                    sigone=1-bright+.5*((1-p)*a[-1]**2-p*a[0]**2)
                    eref=sum(i*x*x for i,x in enumerate(a))
                    out+=record(f'{N}_{ref}_{k}_{phi:g}',bright=bright,supported=supported,signal_before=1-p,signal_after=sigone,reference_before=eref,reference_after=eref+(1-p)-sigone,total_drift=0)
    return out
if __name__=='__main__':write(sys.argv[1],'forecast.csv',forecast())
