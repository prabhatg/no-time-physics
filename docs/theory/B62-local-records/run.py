import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from instrument import observations
from short import calibration

FIELDS=('rotor','spin_transverse','spin_longitudinal','atom')
def read(name):
    with open(name) as f: return list(csv.DictReader(f))
def write(name,rows):
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows: w.writerow({k:format(v,'.13g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
def tags(r):return (r['layout'],r['world'],r['material'],r['launch_id'])
def turn(r):return int(r['ref_turns'])+int(r['ref_subtick'])/4096.
def source(prefix):
    cal=json.loads(Path('piston-short.json').read_text())['pickup']
    events=defaultdict(list)
    for r in read(prefix+'crossings.csv'):
        if r['side']=='radius':
            signed=float(r['signed_energy'])
            assert abs(signed-float(r['direction'])*float(r['energy']))<1e-10
            events[tags(r)].append((turn(r),r['species'],signed))
    encoder={}
    for r in read('forecast-piston.csv' if prefix else 'piston-records.csv'):
        t=turn(r)
        if t in (0.,1.,2.):
            k=tags(r)+(int(t),)
            value=(float(r['encoder_count'])-cal['zero_count'])/cal['counts_per_rod']
            if k in encoder: assert abs(encoder[k]-value)<1e-8
            encoder[k]=value
    rows=[]
    for r in read(prefix+'launches.csv'):
        k=tags(r)
        gates=[0. if r['outcome']!='timeout' and i>=turn(r) else encoder[k+(i,)] for i in (0,1,2)]
        mirror=.8*(gates[0]-2*gates[1]+gates[2])
        rows.append((k,r['outcome'],float(r['outcome_weight']),events[k],mirror))
    return rows

def simulate(mode):
    launch=source('forecast-' if mode=='forecast' else '')
    outputs=[]; paths=[]
    for link in ('A','B'):
        arms=['physical'] if mode=='held' else ['reciprocal','paired']
        for arm in arms:
            delta=({'A':.23-.15,'B':.38-.15}[link] if arm=='physical' else calibration(link,arm))
            groups=defaultdict(lambda: [0.,np.zeros(4,dtype=complex)])
            for k,outcome,w,events,mirror in launch:
                y=np.asarray(observations(events,mirror,delta,held=arm=='physical'))
                for mat in (k[2],'ALL'):
                    g=groups[k[0],k[1],mat]
                    g[0]+=w
                    g[1]+=w*y
                if arm in ('paired','physical'):
                    for field,v in zip(FIELDS,y):
                        paths.append(dict(layout=k[0],world=k[1],material=k[2],launch_id=k[3],outcome=outcome,weight=w,link=link,instrument=field,real=v.real,imag=v.imag))
            for (layout,world,mat),(mass,values) in sorted(groups.items()):
                if mat=='ALL':assert abs(mass-1)<1e-10
                for field,v in zip(FIELDS,values/mass):
                    outputs.append(dict(layout=layout,world=world,material=mat,prepared_mass=mass,link=link,method=arm,instrument=field,real=v.real,imag=v.imag))
    write({'forecast':'forecasts.csv','held':'observations.csv','reconstruct':'conditional.csv'}[mode],outputs)
    write(mode+'-paths.csv',paths)

if __name__=='__main__':simulate(sys.argv[1])
