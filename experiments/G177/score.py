"""Registered scoring; keeps every tested launch denominator and eligible-bin decision."""
from pathlib import Path
from collections import defaultdict
import csv, json, math
from common import LABELS,read_csv,write_csv,load

def group(rows):
    out=defaultdict(list)
    for row in rows:out[row['route'],row['detector']].append(row)
    return out

def moments(row,lab):
    return complex(float(row[lab+'_x_mass']),float(row[lab+'_y_mass']))

def total(rows,key):return sum(float(r[key]) for r in rows)

def compare(route,det,p,actual,plan):
    out=[];eligible=0;fails=0;worst=0.;pooled={}
    for l,r in zip(p,actual,strict=True):
        hp,ha=float(l['home']),float(r['home'])
        use=ha>=plan['eligibility']
        eligible+=int(use)
        for lab in LABELS:
            err=(abs(moments(r,lab)/ha-moments(l,lab)/hp) if hp>0 else 2.) if use else None
            if use:
                fails+=int(err>=plan['complex_limit'])
                worst=max(worst,err)
            out.append(dict(route=route,detector=det,end=float(r['end']),probe=lab,home_pred=hp,home_obs=ha,eligible=int(use),zero_forecast=int(use and hp==0),err=err if use else '',passed=int(err<plan['complex_limit']) if use else ''))
    for lab in LABELS:
        a=sum(moments(r,lab) for r in actual)/total(actual,'home')
        pp=total(p,'home')
        v=sum(moments(r,lab) for r in p)/pp if pp else None
        pooled[lab]=abs(v-a) if v is not None else 2.
    vals={}
    for key in ('home','bypass','blank','timeout'):
        vals['pred_'+key]=total(p,key)
        vals['obs_'+key]=total(actual,key)
        vals['err_'+key]=abs(total(actual,key)-total(p,key))
    norm=sum(vals['obs_'+k] for k in ('home','bypass','blank','timeout'))
    assert abs(norm-1)<1e-10
    for key in ('A','B','exchange'):vals['pooled_err_'+key]=pooled[key]
    vals.update(eligible_bins=eligible,failed_readings=fails,max_eligible_err=worst,
        missed_launch=total(actual,'missed_launch'),missed_entries=total(actual,'missed_entries'))
    passes=all(vals['err_'+k]<plan['yield_limit'] for k in ('home','bypass','blank','timeout')) and max(pooled.values())<plan['complex_limit'] and fails==0
    return dict(route=route,detector=det,**vals,joint_pass=int(passes)),out

def energy(rows,c):
    advance,retreat=total(rows,'up'),total(rows,'down')
    reset=total(rows,'reset_pointer')
    assert abs(advance-retreat-reset)<1.e-10
    a=total(rows,'arm')*c['work_meter']['arm']
    pulse=total(rows,'read_work');capture=total(rows,'capture_work')
    return dict(arms=total(rows,'arm'),reads=total(rows,'reads'),advances=advance,retreats=retreat,net_cell_draw=advance-retreat,
        latch_drive=a,read_drive=pulse,capture_drive=capture,external_drive=a+pulse+capture,
        pointer_heat=reset,latch_heat=total(rows,'reset_latch'),read_heat=pulse,capture_heat=capture,
        reset_heat=reset+total(rows,'reset_latch'),restore_cells=advance-retreat,
        cycle_work=a+pulse+capture+advance-retreat,completion_only_cell_draw=4*total(rows,'reads'),
        missed_launch=total(rows,'missed_launch'),missed_entries=total(rows,'missed_entries'))

def main():
    exp=Path('id.txt').read_text().strip()
    plan=load('plan.json')
    pred,obs=read_csv('forecast.csv.gz'),read_csv('measurements.csv.gz')
    rows=[];bins=[];extra=[]
    if exp=='G177':
        for pr in pred:
            route=pr['route']
            readout=next(int(r['layer']) for r in obs if r['route']==route and r['goal_click']=='1')
            n=int(pr['placements'])
            rows.append(dict(route=route,forecast=n,observed=readout,error=abs(n-readout),passed=int(n==readout)))
    else:
        pred,obs=group(pred),group(obs)
        for (route,det),data in obs.items():
            summary,values=compare(route,det,pred[route,det],data,plan)
            rows.append(summary);bins.extend(values)
        if exp=='T113':
            for route in plan['blind_launch_commands']:
                obj,riv=obs[route,'encounter'],obs[route,'independent']
                matched=max(abs(float(x['reads'])-float(y['reads'])) for x,y in zip(obj,riv))
                assert matched<1e-11
                h=total(obj,'home')-total(riv,'home')
                score,_=compare(route,'use_independent_forecast_for_encounter',pred[route,'independent'],obj,plan)
                extra.append(dict(route=route,max_abs_trigger_bin_difference=matched,home_causal_difference=h,
                    calibrated_causal_difference=total(pred[route,'encounter'],'home')-total(pred[route,'independent'],'home'),
                    rival_failed_clock_tests=score['failed_readings'],rival_home_error=score['err_home'],rival_joint_pass=score['joint_pass']))
        if exp=='T114':
            for route in plan['blind_launch_commands']:
                clear,unclear=obs[route,'scrambled'],obs[route,'encounter']
                extra.append(dict(route=route,home_change=total(clear,'home')-total(unclear,'home'),
                    intervention_home=total(clear,'home'),untreated_home=total(unclear,'home'),
                    scrambled_fails=next(r['failed_readings'] for r in rows if r['route']==route and r['detector']=='scrambled'),
                    untreated_fails=next(r['failed_readings'] for r in rows if r['route']==route and r['detector']=='encounter')))
        if exp=='G176':
            c=load('short-records.json')
            for key,dat in obs.items():
                a=energy(dat,c);p=energy(pred[key],c)
                extra.append(dict(route=key[0],detector=key[1],**a,forecast_cycle_work=p['cycle_work'],
                    forecast_reset_heat=p['reset_heat'],cycle_error=abs(a['cycle_work']-p['cycle_work']),
                    reset_error=abs(a['reset_heat']-p['reset_heat']),completion_only_bias=a['net_cell_draw']-a['completion_only_cell_draw']))
    write_csv('scores.csv',rows)
    if bins:write_csv('bins.csv.gz',bins)
    if extra:write_csv('contrasts.csv',extra)
    draw(exp,rows,extra)

def draw(exp,rows,extra):
    if exp=='G177':
        values=[(r['route']+' '+s,r[s]) for r in rows for s in ('forecast','observed')]
        title='Independent material-rod contact';axis='Placements';limit=None
    elif exp=='G176':
        values=[(r['route']+' '+r['detector']+' '+k,r[k]) for r in extra for k in ('cycle_work','reset_heat')]
        title='Detector energy per launch';axis='Pointer-gap units';limit=None
    elif exp=='T113':
        values=[(r['route']+' '+k,r[k]) for r in extra for k in ('home_causal_difference','calibrated_causal_difference')]
        title='Encounter minus independent home yield';axis='Probability difference per launch';limit=None
    else:
        values=[(r['route']+' '+r['detector'],r['max_eligible_err']) for r in rows]
        title='Largest eligible reunion error';axis='Absolute complex error';limit=.01
    maxv=max([abs(v) for _,v in values]+[limit or .001])*1.05 or .01
    signed=any(v<0 for _,v in values)
    left,base,span=(270,435,150) if signed else (270,270,300)
    h=100+len(values)*36
    lines=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 {h}" role="img"><title>{title}</title><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#153548"><text x="12" y="26" font-size="17">{title}</text><text x="12" y="48" font-size="13">{axis}</text>']
    for i,(label,v) in enumerate(values):
        y=66+36*i;extent=span*v/maxv;x=min(base,base+extent)
        lines.extend([f'<text x="12" y="{y+12}" font-size="12">{label.replace("_"," ")}</text>',f'<rect x="{x:.5f}" y="{y}" width="{abs(extent):.5f}" height="15" fill="#19798a"/>',f'<text x="595" y="{y+12}" font-size="13">{v:.5g}</text>'])
    if limit:
        x=base+span*limit/maxv
        lines.append(f'<line x1="{x:.5f}" y1="57" x2="{x:.5f}" y2="{h-37}" stroke="#c24d35" stroke-dasharray="3 2"/><text x="12" y="{h-8}" font-size="12">Dashed line: registered 0.01 limit.</text>')
    Path('figure.svg').write_text(''.join(lines)+'</g></svg>\n')
if __name__=='__main__':main()
