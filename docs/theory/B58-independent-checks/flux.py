"""Check finite-charge recurrence, energy and conserved Gauss charge on each terminal."""
import argparse
import csv
import gzip
import math
from collections import Counter,defaultdict
from pathlib import Path
from predict import write

def source(path):
    with (path/'wrap-counts.csv').open() as stream:
        rows=list(csv.DictReader(stream))
    contrasts={}
    for tag in ('cos','sin'):
        counts=Counter()
        for r in rows:
            if r['analyzer']!=tag:continue
            if r['initial_Q']=='1':
                assert r['event']=='feeder_refused' and r['selected']=='0'
            elif r['selected']=='1':
                assert r['latch_Q_cost']==r['feeder_Q_cost']=='2'
                counts[r['port']]+=int(r['count'])
        contrasts[tag]=(counts['0']-counts['1'])/(counts['0']+counts['1'])
    with (path/'fit.csv').open() as stream:f=next(csv.DictReader(stream))
    angle=math.atan2(contrasts['sin'],contrasts['cos'])
    result=math.remainder(angle-4*float(f['kappa'])-float(f['chi']),2*math.pi)
    assert abs(result-float(f['delta']))<1e-9
    return result

def records(f):
    with gzip.open(f,'rt') as stream:yield from csv.DictReader(stream)

def main():
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    allrows=[]
    for eid in ('T165','T166','G228','G229','G230'):
        d=args.experiments/eid
        delta=source(d);out=defaultdict(Counter);events=defaultdict(Counter)
        groups={'return_fork':((1,3),(2,)), 'two_junctions':((1,2),(2,),(3,1))}
        for r in records(d/'fine.csv.gz'):
            key=(r['graph'],r['variant'],r['world']);weight=float(r['mass']);acc=out[key]
            field,bank,latch,total=map(float,[r[x] for x in ('field_energy','bank','latch_energy','initial_total')])
            E=list(map(int,r['link_flux'].split(',')));bonds=groups[key[0]]
            energy=sum(v*e*e/2 for v,e in zip((j for part in bonds for j in part),E))
            assert energy==field and field+bank+latch==total and bank>=0 and weight>=0
            st=int(r['stage']);terminal=r['terminal']
            loc=st if terminal=='blocked' else (st+1)%len(bonds)
            cursor=0;stream=[]
            for part in bonds:
                stream.append(sum(E[cursor:cursor+len(part)]));cursor+=len(part)
            assert all((a-stream[i-1]-(i==loc)+(i==0))%5==0 for i,a in enumerate(stream))
            assert (terminal=='home')==(latch==1)
            acc[terminal]+=weight;acc['latch']+=weight*latch;acc['total']+=weight
            acc['field']+=weight*field;acc['bank']+=weight*bank
            acc['max_lap']=max(acc['max_lap'],int(r['lap']));acc['terminal_rows']+=1
        for r in records(d/'visits.csv.gz'):
            key=(r['graph'],r['variant'],r['world']);x=events[key]
            j=int(r['lap']);mark=r['encounter'];v=float(r['mass'])
            x[mark,j]+=v;x[mark]+=v
        for key,v in sorted(out.items()):
            x=events[key]
            assert abs(v['total']-1)<3e-10
            assert abs(x['incident']-x['miss']-v['home'])<3e-10
            assert abs(v['latch']-v['home'])<1e-10
            for j in range(2,v['max_lap']+1):
                assert x['incident',j]<=x['miss',j-1]+1e-10
            allrows.append(dict(experiment=eid,graph=key[0],variant=key[1],world=key[2],rows=v['terminal_rows'],
                         fitted_cyclic_phase=delta,terminal_mass=v['total'],home_per_launch=v['home'],
                         missed_per_launch=1-v['home'],incident_visits=x['incident'],missed_visits=x['miss'],
                         repeat_incident=x['incident']-x['incident',1],latch_work=v['latch'],
                         terminal_field=v['field'],terminal_bank=v['bank']))
    write(args.output,allrows)
if __name__=='__main__':main()
