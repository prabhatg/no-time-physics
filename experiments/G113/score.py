from util import *
import math
def run(out):
    cfg=casefile(); w=float(__import__('fractions').Fraction(cfg['calibration_velocity']))
    counters={r['material']:(int(r['returned'])-int(r['emitted']))/(2*int(r['standard_length'])) for r in rows(ROOT/'G92_standards.csv')}
    stamps=[]; result=[];tests=[]; audit=[]
    for label,n,route,sg in cfg['cases']:
        speeds=[0.]
        for _ in range(n):speeds.append((speeds[-1]+w)/(1+speeds[-1]*w))
        order=list(range(n+1))[::route];last=[]
        for i,v in enumerate(speeds):
            energy=1/math.sqrt(1-v*v); momentum=energy*v
            audit.append(dict(case=label,station=i,energy=energy,momentum=momentum,rest_mass_squared=energy**2-momentum**2))
            tests.append((label+' mass '+str(i),abs(energy**2-momentum**2-1),'<=',1e-10))
        for nonce in range(2):
            local=sg*cfg['first_epoch']+nonce*cfg['pulse_gap']; v=speeds[order[0]]
            t=local/math.sqrt(1-v*v); x=v*t
            stamps.append(dict(case=label,nonce=nonce,hop=0,station=order[0],lab_t=t,lab_x=x,local=local,A=counters['A']*local,B=counters['B']*local))
            for hop,j in enumerate(order[1:],1):
                v=speeds[j]; direction=1 if v*t>x else -1
                arrive=(direction*t-x)/(direction-v)
                tests.append((f'{label} causal {nonce}/{hop}',arrive-t,'>=',0))
                t=arrive;x=t*v;local=t*math.sqrt(1-v*v)
                stamps.append(dict(case=label,nonce=nonce,hop=hop,station=j,lab_t=t,lab_x=x,local=local,A=counters['A']*local,B=counters['B']*local))
            last.append(stamps[-1])
        gap=last[1]['local']-last[0]['local']
        result.append(dict(case=label,ratio=gap/cfg['pulse_gap'],A_recv_gap=last[1]['A']-last[0]['A'],B_recv_gap=last[1]['B']-last[0]['B']))
    tests+=comparisons(rows(ROOT/'forecast.csv'),result,['case'],['ratio','A_recv_gap','B_recv_gap'])
    tests.append(('three-hop fixed-delay rival error',abs(result[2]['ratio']-1),'>=',.5))
    save(out,'observations.csv',result);save(out,'stamps.csv',stamps);save(out,'relay_ledger.csv',audit)
    check(out,tests);plot(out,'Free relay chain: clock-gap ratio','Received interval / emitted interval',[(r['case'],r['ratio']) for r in result])
if __name__=='__main__':run(sys.argv[1])
