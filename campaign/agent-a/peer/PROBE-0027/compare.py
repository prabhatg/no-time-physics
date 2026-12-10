"""Compare only forecasts, never reunion truth. No feedback into either forecast."""
import json,sys
from pathlib import Path

def compare(energy,counts,altenergy,altcounts):
    assert energy['momentum_closure']==altenergy['momentum_closure']
    diff_forecast=[];diff_slope=[];jumps=[];legs=[]
    for row in counts['trips']:
        for s in 'XY':
            k=str(row['trip'])+'-'+s
            a,b=row[s],altcounts[k]
            assert ('no_call' in a)==('no_call' in b)
            if 'no_call' in a:continue
            assert a['receptions']==b['receptions']
            jumps.append(abs(a['jump']-b['jump']))
            diff_slope.extend(abs(a[key]-b[key]) for key in ('a_out','a_back','b_out','b_back'))
            assert (a['forecast'] is None)==(b['forecast'] is None)
            if b['forecast'] is not None:diff_forecast.append(abs(a['forecast']-b['forecast']))
    assert len(altcounts)==2*len(counts['trips'])
    for key,range_b in energy['ledger_forecast'].items():
        legs.extend(abs(x-y) for x,y in zip(range_b,altenergy['ledger_forecast'][key]))
    assert len(legs)==18
    return dict(issued=len(altcounts),count_called=len(diff_forecast),max_abs_jump=max(jumps,default=None),
                max_abs_slope=max(diff_slope,default=None),max_abs_count=max(diff_forecast,default=None),
                max_abs_ledger_endpoint=max(legs))

if __name__=='__main__':
    print(json.dumps(compare(*(json.loads(Path(p).read_text()) for p in sys.argv[1:])),indent=1))
