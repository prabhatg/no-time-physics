"""Validate calibrated geometry and actual gated clock and calorimeter readings."""
import argparse
import cmath
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from gravity import read
from material import mechanics,calibrate
from predict import write

def check_gravity(e,o):
    predicted=read(o/'geometry-forecast.csv')
    obs={(r['layout'],r['world'],r['obs']):float(r['real']) for r in read(e/'G226'/'instrument.csv')}
    records=[]
    for r in predicted:
        if r['world']!='split':continue
        tag='across' if float(r['r'])<1.5 else 'outside'
        for field,prop in [('proper_rod_change','rod'),('outer_radar_change','radar')]:
            for world in ('spread','alias'):
                y=obs[r['layout'],world,tag+'/'+prop]
                pred=float(r[field])
                assert abs(y-pred)<.00025
                records.append(dict(layout=r['layout'],world=world,station=tag,meter=prop,predicted=pred,held=y,error=abs(y-pred)))
    write(o/'geometry-checks.csv',records)
    d=e/'T163'
    budgets={(r['layout'],r['world'],r['material']):r for r in read(d/'detector.csv')}
    inst={(r['layout'],r['world'],r['obs']):complex(float(r['real']),float(r['imag'])) for r in read(d/'instrument.csv')}
    group=defaultdict(list)
    for r in read(d/'branches.csv'):
        group[r['layout'],r['world'],r['material']].append(r)
    out=[]
    for key,rows in sorted(group.items()):
        total=0;visited=0;cap=0;allphase=[0j,0j]
        for launch in sorted(set(r['launch'] for r in rows)):
            legs=sorted((r for r in rows if r['launch']==launch),key=lambda r:int(r['plane']))
            assert len(legs)==2;before=float(legs[0]['launch_weight']);total+=before
            for r in legs:
                h=float(r['captured']);visited+=before;cap+=h;tau=float(r['proper_carrier'])
                for j,omega in enumerate((2,4.7)):allphase[j]+=h*cmath.exp(1j*omega*tau)
                assert abs(before-float(r['at_risk']))<3e-12
                before-=h;assert abs(before-float(r['missed']))<3e-12
        vals=[abs(z/cap-inst[key[0],key[1],key[2]+'/all/'+tag]) for z,tag in zip(allphase,('spring','doublet'))]
        b=budgets[key];cost=1+visited+2*cap
        for k,v in [('no_capture',1-cap),('missed_visits',visited-cap),('store_spent',cost)]:
            assert abs(v-float(b[k]))<2e-11
        assert max(vals)<2e-10 and abs(total-1)<1e-12
        out.append(dict(layout=key[0],world=key[1],material=key[2],yield_per_launch=cap,no_capture=1-cap,missed_visits=visited-cap,
                        total_store_spent=cost,conditional_clock_error=max(vals)))
    write(o/'detector-checks.csv',out)

def check_material(e,o):
    d=e/'G233';cfg=json.loads((d/'design.json').read_text());chi,se=calibrate(d/'reference.csv',cfg)
    mech={}
    for c in cfg['cases']:
        vals=mechanics(c);obs={r['observable']:float(r['value']) for r in read(d/'observations.csv') if r['case']==c['name']}
        pred=dict(action=vals['signed_action'],work=vals['work'],terminal_relative=vals['endpoint_x']-vals['endpoint_support'],
                  terminal_support=vals['endpoint_support'],terminal_support_v=vals['velocity_support'],
                  support_energy=(c['M']*vals['velocity_support']**2+c['K']*vals['endpoint_support']**2)/2)
        err=max(abs(obs[k]-v) for k,v in pred.items());assert err<2e-9
        mech[c['name']]=dict(case=c['name'],chi=chi,sigma_chi=se,laboratory_coordinate_max_error=err,**pred)
    write(o/'support-checks.csv',list(mech.values()))
    d=e/'G234';rows=defaultdict(list)
    for r in read(d/'raw.csv'):rows[r['case'],r['world']].append(r)
    obs={(r['case'],r['world'],r['observable']):float(r['value']) for r in read(d/'observations.csv')}
    out=[]
    for key,records in sorted(rows.items()):
        mass=mean=m2=0
        for r in records:
            before=int(r['mode_in'])+int(r['receiver_in']);after=int(r['mode_out'])+int(r['receiver_out']);assert before==after
            w=float(r['probability']);q=float(r['heat']);mass+=w;mean+=w*q;m2+=w*q*q
        v=m2-mean**2
        err=max(abs(mean-obs[*key,'calorimeter_heat']),abs(v-obs[*key,'bath_variance']))
        assert abs(mass-1)<1e-9 and err<1e-9
        out.append(dict(case=key[0],world=key[1],launch_mass=mass,mean_signed_heat=mean,heat_variance=v,max_error=err))
    write(o/'heat-checks.csv',out)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path);p.add_argument('kind',choices=['gravity','material']);a=p.parse_args()
    (check_gravity if a.kind=='gravity' else check_material)(a.experiments,a.output)
