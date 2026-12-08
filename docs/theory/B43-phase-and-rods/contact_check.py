"""Reconstruct detector and rod records from local interaction summaries and undirected bonds."""
import argparse
import math
from collections import defaultdict,deque
from pathlib import Path

import numpy as np
from clock_audit import load,save

FIELDS=('home','bypass','blank','timeout','reads','arms','progress','missed_returns','missed_launches','lifted','kinetic_delta','rod_mass','external_drive','reset_heat','cycle_work')
def waiting(k,p,q):
    if k<0:return 0.,0.,1.
    # A sequence of two geometrically distributed waiting periods, each at least one receipt.
    fired=sum((1-p)**(j-1)*p*(1-q)**(k-j-1)*q for j in range(1,k))
    part=sum((1-p)**(j-1)*p*(1-q)**(k-j) for j in range(1,k+1))
    return fired,part,(1-p)**k+part

def spans(base):
    bonds=defaultdict(list)
    for r in load(base/'rod-bonds.csv'):
        bonds[r['world'],r['route'],int(r['latch'])].append((int(r['a']),int(r['b'])))
    sweeps={}
    for r in load(base/'rod-sweeps.csv'):
        sweeps[r['world'],r['route'],int(r['latch']),int(r['frontier_round'])]=(int(r['reached_count']),int(r['target_seen']))
    out={}
    for key,edges in sorted(bonds.items()):
        world,route,on=key
        n=max(max(e) for e in edges)+1
        target={'amber':2,'violet':3}[route]
        transition=np.eye(n,dtype=int)
        for i,j in edges:transition[i,j]=transition[j,i]=1
        # Registered breadth-first paths use a queue and raw edges; powers check every layer.
        depths={0:0};queue=deque([0])
        while queue:
            current=queue.popleft()
            for i,j in edges:
                neighbor=j if i==current else i if j==current else None
                if neighbor is not None and neighbor not in depths:
                    depths[neighbor]=depths[current]+1
                    queue.append(neighbor)
        for k in range(n):
            reachable=np.linalg.matrix_power(transition,k)[0]>0
            observed=(int(reachable.sum()),int(reachable[target]))
            assert observed==(sum(v<=k for v in depths.values()),int(depths[target]<=k))
            assert observed==sweeps.pop((*key,k)),(key,k,observed)
            if reachable[target]:
                out[key]=k;break
        assert key in out
    assert not sweeps
    return out

def run(base,out):
    ds=spans(base)
    contacts=defaultdict(lambda:defaultdict(list))
    for r in load(base/'contact-records.csv.gz'):
        contacts[r['world'],r['route']][int(r['bin'])].append(r)
    outputs={(r['world'],r['route'],r['detector'],int(r['bin'])):r for r in load(base/'raw-outputs.csv')}
    report=[]
    for (world,route),stages in sorted(contacts.items()):
        last=max(stages)
        assert sorted(stages)==list(range(1,last+1))
        # Births of the first home receipt are fixed by records at each ordinal.
        firstmass={t:sum(float(r['mass']) for r in stages[t] if int(r['first'])==t) for t in stages}
        firstmass[-1]=max(0.,1-sum(firstmass.values()))
        assert abs(sum(firstmass.values())-1)<1e-10
        for det in ('encounter','independent'):
            totals=dict.fromkeys(FIELDS,0.)
            discrepancies=dict.fromkeys(FIELDS,0.)
            for t,records in sorted(stages.items()):
                sums=dict.fromkeys(FIELDS,0.)
                assert abs(sum(float(r['mass']) for r in records)-1)<1e-10
                for r in records:
                    mass=float(r['mass']);first=int(r['first']);on=int(r['latch'])
                    for start,prior in ([(first,1.)] if det=='encounter' else firstmass.items()):
                        armed=1<=start<=t
                        fire,part,survival=waiting(t-start if armed else -1,.67,.55)
                        stay=survival if t==last else 0.
                        end=fire+stay
                        joint=prior*mass
                        home=fire*.76*(r['pad']=='H')
                        bypass=fire*.76*(r['pad']=='B')
                        for col,value in [('home',home),('bypass',bypass),('blank',fire-home-bypass),('timeout',stay),('reads',fire),('arms',armed*end),('progress',2*fire+(part if t==last else 0.)),('lifted',on*end),('rod_mass',ds[world,route,on]*end),('missed_launches',float(first>0)*end-home)]:
                            sums[col]+=joint*value
                        sums['missed_returns']+=prior*float(r['visits'])*end-joint*home
                        sums['kinetic_delta']+=prior*float(r['kinetic_delta'])*end
                sums['external_drive']=.2*sums['arms']+.07*sums['reads']+.13*sums['home']+.21*sums['bypass']
                sums['reset_heat']=sums['progress']+.2*sums['arms']
                sums['cycle_work']=sums['progress']+sums['external_drive']
                raw=outputs.pop((world,route,det,t))
                for col,val in sums.items():
                    delta=abs(val-float(raw[col]))
                    assert delta<2e-10,(world,route,det,t,col,val,raw[col])
                    discrepancies[col]=max(discrepancies[col],delta)
                    totals[col]+=val
            report.append(dict(world=world,route=route,detector=det,rows=last,
                               unlatched_span=ds[world,route,0],latched_span=ds[world,route,1],
                               ever_reached_home=sum(firstmass.values())-firstmass[-1],
                               max_abs_discrepancy=max(discrepancies.values()),**totals))
    assert not outputs
    save(out/'contact-rod-reconstruction.csv',report)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.source,args.out)
