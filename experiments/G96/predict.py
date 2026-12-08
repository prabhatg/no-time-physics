from pathlib import Path
import sys,json
from fractions import Fraction as F
from io_study import ROOT,read,write
def main(out):
    cfg=json.loads((ROOT/'inputs.json').read_text())
    cal=read(ROOT/'G95_calibration.csv')[0];std=read(ROOT/'G92_standards.csv');old=read(ROOT/'G95_fitted.csv')[0]
    def standard(material):
        r=next(r for r in std if r['material']==material)
        return 24/(int(r['returned'])-int(r['emitted']))
    pa,pb=standard('A'),standard('B')
    d=(int(cal['last'])-int(cal['first']))/int(cal['reference_periods'])
    beta=(d-1)/3
    assert abs(beta-float(F(old['beta'])))<1e-12 and pa==float(old['A_period']) and pb==float(old['B_period'])
    write(out,'calibration.csv',[dict(beta=beta,A_period=pa,B_period=pb,G95_fit_error=abs(beta-float(F(old['beta']))))])
    ledger=read(ROOT/'T32_source_ledger.csv')
    def field(rows,key):
        return [sum(float(r[key])*min(x,int(r['site']))*(12-max(x,int(r['site'])))/12 for r in rows) for x in range(13)]
    forecast=[]
    for case in cfg['cases']:
        rows=[r for r in ledger if r['case']==case];before=field(rows,'energy_before');after=field(rows,'energy_after')
        add=[dict(site=r['site'],gain=max(0.,float(r['delta_energy']))) for r in rows]
        deposits=[a+b for a,b in zip(before,field(add,'gain'))]
        for x in cfg['clock_receivers']:
            for model,phi,opt in [('common',after,True),('clock_only',after,False),('total_only',before,True),('ignore_donor',deposits,True)]:
                db,da=1+beta*before[x],1+beta*phi[x]
                radar=12/pa*beta*sum(phi[i]+phi[i+1]-before[i]-before[i+1] for i in range(x)) if opt else 0.
                forecast.append(dict(case=case,receiver=x,model=model,phi_before=before[x],phi_after=phi[x],
                                     B_frequency_change=db/da-1,B_interval_change=pb/pa*(da-db),radar_change=radar))
    write(out,'forecast.csv',forecast)
if __name__=='__main__':main(Path(sys.argv[1]))
