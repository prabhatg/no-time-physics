import csv,json,sys
import numpy as np
from scipy import __version__ as scipy_version
from xml.sax.saxutils import escape
from observe import apparatus
def read(name):
    with open(name) as f:return json.load(f)
def write(name,x):
    with open(name,'w') as f:json.dump(x,f,indent=2,sort_keys=True,allow_nan=False);f.write('\n')
p=read('design.json');cal=read('calibration.json');cases=read('cases.json');hidden=read('source.json');fc=read('forecasts.json')
rows=[]
for c in cases:
    k=c['case'];a=fc[k];need=len(c['contacts'])+1
    status='missed_return' if c['return_budget']<need else 'exhausted_record' if c['memory_slots']<1 else 'returned'
    row={'case':k,'status':status,'candidate':a['candidate'],'rival':a['rival'],'observed':None,'error':None,'rival_error':None,'solver_difference':None}
    if status=='returned':
        obs=apparatus(p['kind'],c,hidden[k],cal)
        alternate=apparatus(p['kind'],c,hidden[k],cal,True)
        if p['kind'].startswith('dimer_'):
            from observe import observed_dimer
            _,aux=observed_dimer(p['kind'],c,hidden[k],cal,False)
            row.update(aux)
        row.update(observed=obs,error=a['candidate']-obs,rival_error=a['rival']-obs,solver_difference=alternate-obs)
    rows.append(row)
with open('readings.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(col for row in rows for col in row)));w.writeheader();w.writerows(rows)
ret=[r for r in rows if r['status']=='returned']
stats={s:sum(r['status']==s for r in rows) for s in ['returned','missed_return','exhausted_record']}
stats.update(issued=len(rows),tolerance=p['tolerance'],candidate_exceedances=sum(abs(r['error'])>p['tolerance'] for r in ret),rival_exceedances=sum(abs(r['rival_error'])>p['tolerance'] for r in ret),max_abs_candidate=max(abs(r['error']) for r in ret),max_abs_rival=max(abs(r['rival_error']) for r in ret),max_solver_difference=max(abs(r['solver_difference']) for r in ret))
write('scores.json',stats)
height=100+len(ret)*24; maxerr=max(stats['max_abs_candidate'],stats['max_abs_rival'],0.01)*1.05
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" viewBox="0 0 760 {height}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="12" fill="#222"><text x="8" y="18">{escape(p["identifier"])} signed forecast minus observed ({escape(p["unit"])})</text><text x="8" y="37">Blue circle = candidate. Red square = rival. Range ±{maxerr:.4g}. Missing records appear in readings.csv.</text>']
for i,r in enumerate(ret):
    y=63+24*i;cx=435+280*r['error']/maxerr;rx=435+280*r['rival_error']/maxerr
    svg.extend([f'<text x="8" y="{y+4}">{escape(r["case"])}</text>',f'<path d="M155 {y}h560" stroke="#ddd"/><path d="M435 {y-7}v14" stroke="#444"/>',f'<rect x="{rx-4:.2f}" y="{y-4}" width="8" height="8" fill="#b34b35"/><circle cx="{cx:.2f}" cy="{y}" r="3" fill="#156099"/>'])
svg.append('</g></svg>')
open('figure.svg','w').write('\n'.join(svg)+'\n')
