"""Analytic Green-function response and mixture moments."""
import sys
from fractions import Fraction as F
from common import read,table,inputs

def forecast():
    calibration=read('G95_fitted.csv')[0]
    beta=F(calibration['beta']); A=int(calibration['A_period']); B=int(calibration['B_period'])
    cfg=inputs(); L=cfg['ends'][1]; flight=cfg['fronts_per_tile']
    sources=read('T32_source_ledger.csv')
    def times(site,b,r):
        def delay(x): return 1+2*beta*min(x,site)*(L-max(x,site))/L
        return F(B,A)*delay(b),F(flight,A)*sum(delay(i)+delay(i+1) for i in range(r))
    rows=[]
    for case in dict.fromkeys(row['case'] for row in sources):
        records=[row for row in sources if row['case']==case]
        den=sum(F(row['energy_after']) for row in records)
        probs={int(row['site']):F(row['energy_after'])/den for row in records}
        donor=int(max(records,key=lambda row:F(row['energy_before']))['site'])
        for b,r in cfg['pairs']:
            periods={s:times(s,b,r)[0] for s in probs}
            echoes={s:times(s,b,r)[1] for s in probs}
            avg=lambda values:sum(probs[s]*values[s] for s in probs)
            m=avg(periods); t=avg(echoes); before=times(donor,b,r)
            for model in ('shared','independent','mean'):
                resolved=model!='mean'
                cov=avg({s:(periods[s]-m)*(echoes[s]-t) for s in probs}) if model=='shared' else 0
                f=avg({s:before[0]/periods[s]-1 for s in probs}) if resolved else before[0]/m-1
                vals=dict(period_change=m-before[0],echo_change=t-before[1],period_variance=avg({s:(periods[s]-m)**2 for s in probs}) if resolved else 0,echo_variance=avg({s:(echoes[s]-t)**2 for s in probs}) if resolved else 0,cov=cov,mean_ratio_minus_one=f,pooled_ratio_minus_one=before[0]/m-1)
                rows.append(dict(case=case,b=b,r=r,model=model,**{k:format(float(v),'.15g') for k,v in vals.items()}))
    return rows
if __name__=='__main__': table(sys.argv[1],'forecast.csv',forecast())
