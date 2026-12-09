"""Run from an extracted archive. Frozen models and data are selected by study.json."""
import csv
import importlib
import json
import sys
from collections import defaultdict
from pathlib import Path

cfg=json.loads(Path('study.json').read_text())
eid=cfg['id']
m=importlib.import_module(cfg['module'])

def write(name,header,rows):
    with open(name,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header)
        for row in rows:out.writerow([format(v,'.12g') if isinstance(v,float) else v for v in row])

def forecast():
    rows=m.run(eid,'predict')
    write('predictions.csv',['case','rule','reading','prediction','tolerance'],rows)
    if cfg['module']=='material':
        write('weak-shots.csv',['shot','work','phase_rad'],m.pilots())
        write('width-pilot.csv',['material','mass','omega','sigma_x'],
              [(w,m.MASS,.9,(2*m.CHI3*s*m.MASS*.9)**-.5) for w,s in m.SCALES.items()])
    if eid=='T183':
        # Numerical forecast of the endpoint clocks under each fault and delay,
        # without access to the later observed reference or spring marks.
        out=[]
        for layout in m.layouts():
            for d,j,w in m.branches():
                v=m.forecast_branch(layout,d,j,'directional')
                out.append([*layout,d,j,w,v['rotor'],v['doublet']])
        write('branch-forecast.csv',['length','bank','vent','fault','delay','opportunity','weight','rotor','doublet'],out)

def score():
    pred={}
    with open('predictions.csv') as f:
        for r in csv.DictReader(f):pred[r['case'],r['rule'],r['reading']]=float(r['prediction'])
    observed={};scores=[]
    if eid=='T183':
        for case,rule,key,est,v,tol in m.run(eid,'measure'):
            observed[case,key]=v
            scores.append([case,rule,key,est,v,abs(est-v),tol,int(abs(est-v)<=tol)])
    else:
        for case,rule,key,v,tol in m.run(eid,'measure'):
            observed[case,key]=v
            est=pred[case,rule,key]
            scores.append([case,rule,key,est,v,abs(est-v),tol,int(abs(est-v)<=tol)])
    write('observations.csv',['case','reading','observed'],[(*k,v) for k,v in observed.items()])
    write('scores.csv',['case','rule','reading','prediction','observed','error','tolerance','pass'],scores)
    groups=defaultdict(list)
    for r in scores:groups[r[1]].append(r)
    totals=[[k,len(g),sum(r[-1] for r in g),max(r[5] for r in g),
             sum((r[5]/(r[6]/2))**2 for r in g) if eid=='T190' else ''] for k,g in groups.items()]
    write('summary.csv',['rule','readings','passed','max_abs_error','chi_square_13_fixed'],totals)
    if cfg['module']=='powered':
        out=[]
        for layout in m.layouts():
            for delay,j,w in m.branches():
                v=m.evaluate_branch(layout,delay,j);fine=m.evaluate_branch(layout,delay,j,960)
                out.append([*layout,delay,j,w,*[v[k] for k in ('stop','A','B','funded','rod','heat','spent','ref_work','attempts','captured','rotor','doublet','real','imag')],
                            max(abs(v[k]-fine[k]) for k in ('rotor','doublet','real','imag','rod','heat','spent'))])
        write('launches.csv',['length','bank','vent','fault','delay','opportunity','weight','stop','primary','wrapped_second','funded_duration','rod','heat','total_debit','reference_debit','polls','capture','rotor','doublet','atom_real','atom_imag','refinement_delta'],out)
    # Bar lengths encode the fraction passing on each registered model, tabulated in summary.csv.
    bars=[]
    for i,(rule,n,p,*_) in enumerate(totals):
        y=69+44*i
        bars.append(f'<text x="10" y="{y}">{rule}</text><rect x="172" y="{y-15}" width="{225*p/n:.2f}" height="17" fill="#197674"/><text x="410" y="{y}">{p}/{n}</text>')
    Path('figure.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="550" height="218" viewBox="0 0 550 218"><title>'+eid+' readings within tolerance</title><rect width="550" height="218" fill="white"/><g font-family="sans-serif" fill="#132f44"><text x="10" y="28" font-size="19">'+eid+' · Readings within tolerance</text>'+''.join(bars)+'</g></svg>\n')

if __name__=='__main__':
    {'forecast':forecast,'score':score}[sys.argv[1]]()
