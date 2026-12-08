"""Solve the built circuit and propagate stamped pulse records between ports."""
from common import inputs,read,table,bars,checked
from fractions import Fraction as F
from collections import defaultdict
import heapq,itertools,sys
import numpy as np

def build(mode,cfg):
    arm=cfg['resistance']; delays=cfg['delay']
    if mode=='star': return [(i,3,arm[i],delays[i]) for i in range(3)]
    # Equivalent triangle from the calibrated sum of pairwise resistance products.
    product_sum=sum(a*b for a,b in itertools.combinations(arm,2))
    return [(i,j,product_sum/arm[3-i-j],1 if mode=='triangle_fast' else delays[i]+delays[j])
            for i,j in itertools.combinations(range(3),2)]

def nodal(edges,boundary):
    n=1+max(max(e[:2]) for e in edges)
    lap=np.zeros((n,n))
    for i,j,r,_ in edges:
        lap[i,i]+=1/r; lap[j,j]+=1/r
        lap[i,j]-=1/r; lap[j,i]-=1/r
    v=np.array(boundary+[0]*(n-len(boundary)),dtype=float)
    if n>3: v[3:]=np.linalg.solve(lap[3:,3:],-lap[3:,:3]@v[:3])
    return (lap@v)[:3]

def first_hits(edges,source):
    adjacency=defaultdict(list)
    for i,j,r,t in edges:
        adjacency[i].append((j,1/r,t)); adjacency[j].append((i,1/r,t))
    q=[(0,source,1.)]; hits=defaultdict(list)
    while q:
        stamp,node,mass=heapq.heappop(q)
        if stamp and node<3:
            hits[node].append((stamp,mass)); continue
        weight=sum(g for _,g,_ in adjacency[node])
        for other,g,delay in adjacency[node]:
            heapq.heappush(q,(stamp+delay,other,mass*g/weight))
    return hits

def run(out):
    cfg=inputs(); names=cfg['names']; data={}; checks=[]
    for mode in cfg['modes']:
        edges=build(mode,cfg)
        for n,volt in enumerate(cfg['voltages']):
            currents=nodal(edges,volt)
            checks.append((mode+f' conservation {n}',abs(sum(currents)),'<=',1e-11))
            for name,current in zip(names,currents):
                data[mode,f'volts{n}','all',name,'out_current']=current
        for i,source in enumerate(names):
            hits=first_hits(edges,i)
            checks.append((mode+' mass '+source,abs(sum(m for entries in hits.values() for _,m in entries)-1),'<=',1e-11))
            for j,target in enumerate(names):
                records=hits[j]; data[mode,'pulse',source,target,'first_mass']=sum(m for _,m in records)
                if records: data[mode,'pulse',source,target,'earliest']=min(t for t,_ in records)
    rows=[]
    for r in read('forecast.csv'):
        key=tuple(r[c] for c in ('mode','test','source','port','observable'))
        actual=data.pop(key)
        rows.append({**r,'value':format(actual,'.12g')})
        checks.append((' '.join(key),abs(actual-float(F(r['value']))),'<=',1e-11))
    assert not data
    table(out,'observations.csv',rows); checked(out,checks)
    bars(out,'First boundary hit for a launch at station A','Fraction of all launches',[(r['mode']+' to '+r['port'],float(r['value'])) for r in rows if r['source']=='A' and r['observable']=='first_mass' and r['mode']!='triangle_fast'])
if __name__=='__main__': run(sys.argv[1])
