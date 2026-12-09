import csv
import sys
from collections import defaultdict
from pathlib import Path
from apparatus import collect, emit, reveal
from forecast import forecast
eid=Path('id.txt').read_text().strip()
def score():
    obs=reveal(2048); fine=reveal(4096);rows=[];groups=defaultdict(list)
    with open('predictions.csv') as f:
        for r in csv.DictReader(f):
            id=r['id'];key=r['reading'];rule=r['rule']
            val=obs[id][key];low=float(r['lower']);high=float(r['upper'])
            err=abs(float(r['midpoint'])-val);hw=float(r['halfwidth'])
            covered=int(low-1e-5<=val<=high+1e-5)
            cert=int(hw+1e-5<=.01)
            row=(id,rule,key,low,high,val,err,covered,hw,cert,int(err<=.01),abs(val-fine[id][key]))
            rows.append(row);groups[rule].append(row)
    emit('scores.csv',['id','rule','reading','lo','hi','observed','point_error','covered','halfwidth','claims_certificate','point_pass','refinement'],rows)
    totals=[]
    for rule,rr in groups.items():
        totals.append((rule,len(rr),sum(r[7] for r in rr),sum(r[9] for r in rr),
            sum(r[9] and r[6]>.01 for r in rr),sum(r[10] for r in rr),max(r[8] for r in rr),max(r[11] for r in rr)))
    emit('summary.csv',['rule','readings','covered','certified','false_certificates','point_pass','max_halfwidth','max_refinement'],totals)
    cols=['#236668','#9b5619']; bars=[]
    for i,t in enumerate(totals):
        y=70+55*i
        bars.append(f'<text x="16" y="{y}">{t[0]}</text><rect x="166" y="{y-14}" width="{240*t[3]/t[1]:.2f}" height="16" fill="{cols[i]}"/><text x="416" y="{y}">{t[3]}/{t[1]}</text>')
    Path('figure.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="570" height="170"><title>'+eid+' claimed 0.01 certificates</title><rect width="570" height="170" fill="white"/><g font-family="sans-serif"><text x="16" y="32">'+eid+' · Claimed 0.01 certificates (including false claims)</text>'+''.join(bars)+'</g></svg>\n')
if __name__=='__main__':
    {'meters':collect,'forecast':lambda:forecast(eid),'score':score}[sys.argv[1]]()
