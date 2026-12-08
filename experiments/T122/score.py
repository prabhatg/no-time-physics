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

def lower_bound(obs,route,det,plan):
    a,b=obs[route,det,'first'],obs[route,det,'second']
    rows=[]
    for l,r in zip(a,b):
        ha,hb=float(l['home']),float(r['home'])
        if min(ha,hb)<plan['eligibility']:continue
        for lab in LABELS:
            z0=moments(l,lab)/ha;z1=moments(r,lab)/hb
            rows.append(dict(route=route,detector=det,end=float(r['end']),probe=lab,
                low_real=z0.real,low_imag=z0.imag,high_real=z1.real,high_imag=z1.imag,
                lower_bound=abs(z0-z1)/2))
    return rows

def check_pairs():
    import apparatus as A
    rows=[]
    for n in (1,2,3):
        a=A.short_return(n,0);b=A.short_return(n,.8)
        for x,y in zip(a,b):
            amp=max(abs(c-d) for u,v in zip(x['plus'],y['plus']) for c,d in zip(u,v))
            rows.append(dict(units=n,stamp=x['stamp'],frequency_one=x['frequency'],frequency_two=y['frequency'],
                abs_frequency_change=abs(x['frequency']-y['frequency']),largest_conditional_Ramsey_probability_change=amp))
    return rows

def figure(exp,rows):
    title={'T122':'Short-calibrated memory forecast','T123':'Largest unavoidable worst-world error',
           'T124':'Local triple-delay calibration','G186':'Cycle-work forecast error','G187':'Material contact distance'}[exp]
    choices=[]
    for r in rows:
        if exp=='G187':choices.extend([(r['route']+' '+k,r[k]) for k in ('forecast','observed')])
        elif exp=='T123':
            choices.append((r['route']+' '+r['detector'],r['max_lower_bound']))
        elif exp=='G186':
            choices.append((r['route']+' '+r['detector']+' '+r['model'],r['err_cycle_work']))
        elif r['detector']=='encounter':
            choices.append((r['route']+' '+r['case']+' '+r['model'],r['max_eligible_err']))
    vmax=max([.01]+[v for _,v in choices])*1.07
    h=105+28*len(choices)
    units={'G187':'Rod placements','G186':'Gap units per launch'}.get(exp,'Absolute complex error')
    el=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {h}" role="img"><title>{title}</title><rect width="100%" height="100%" fill="white"/><g fill="#153548" font-family="sans-serif"><text x="12" y="25" font-size="18">{title}</text><text x="12" y="46" font-size="13">{units}</text>']
    for k,(lab,v) in enumerate(choices):
        y=60+28*k;el.append(f'<text x="12" y="{y+12}" font-size="12">{lab.replace("_"," ")}</text><rect x="250" y="{y}" width="{310*v/vmax:.5f}" height="14" fill="#216987"/><text x="580" y="{y+12}" font-size="12">{v:.5g}</text>')
    if exp!='G187':
        x=250+310*.01/vmax
        el.append(f'<path d="M{x:.5f},54 V{h-34}" stroke="#aa503d" stroke-dasharray="3 2"/><text x="12" y="{h-10}" font-size="12">Dashed line marks 0.01.</text>')
    Path('figure.svg').write_text(''.join(el)+'</g></svg>\n')

def main():
    exp=Path('id.txt').read_text().strip();plan=load('plan.json')
    pr,raw=read_csv('forecast.csv.gz'),read_csv('measurements.csv.gz')
    if exp=='G187':
        rows=[]
        for f in pr:
            d=next(int(r['layer']) for r in raw if r['route']==f['route'] and r['goal_click']=='1')
            p=int(f['placements'])
            rows.append(dict(route=f['route'],forecast=p,observed=d,unit_only=int(f['unit_only']),error=abs(p-d),passed=int(p==d)))
        write_csv('scores.csv',rows);figure(exp,rows);return
    obs=defaultdict(list);fore=defaultdict(list)
    for r in raw:obs[r['route'],r['detector'],r['case']].append(r)
    for r in pr:fore[r['route'],r['detector'],r['case'],r['model']].append(r)
    rows=[];bins=[];extras=[]
    for (route,det,case,model),pp in fore.items():
        zz=obs[route,det,case]
        summary,vals=compare(route,det,pp,zz,plan)
        rows.append(dict(**summary,case=case,model=model,lag_coefficient=float(pp[0]['inferred_lag_weight'])))
        bins.extend([dict(**v,case=case,model=model) for v in vals])
        if exp=='G186':
            ee=energy(zz,load('short-records.json'));ep=energy(pp,load('short-records.json'))
            extras.append(dict(route=route,detector=det,model=model,**ee,
                pred_cycle_work=ep['cycle_work'],err_cycle_work=abs(ep['cycle_work']-ee['cycle_work']),
                pred_reset_heat=ep['reset_heat'],err_reset_heat=abs(ep['reset_heat']-ee['reset_heat']),
                pred_missed_launch=ep['missed_launch'],pred_missed_entries=ep['missed_entries']))
    for route,det,case in obs:
        if det=='encounter':
            assert max(abs(float(i['reads'])-float(j['reads'])) for i,j in zip(obs[route,'encounter',case],obs[route,'independent',case]))<1e-11
    if exp=='T123':
        all_bounds=[]
        for route in plan['blind_launch_commands']:
            for det in ('encounter','independent'):
                rr=lower_bound(obs,route,det,plan)
                all_bounds.extend(rr)
                extras.append(dict(route=route,detector=det,common_comparisons=len(rr),over_limit=sum(r['lower_bound']>=.01 for r in rr),max_lower_bound=max(r['lower_bound'] for r in rr)))
        write_csv('bounds.csv.gz',all_bounds)
        write_csv('local-law-check.csv',check_pairs())
    write_csv('scores.csv',rows);write_csv('bins.csv.gz',bins)
    if extras:write_csv('contrasts.csv',extras)
    figure(exp,extras if extras else rows)
if __name__=='__main__':main()
