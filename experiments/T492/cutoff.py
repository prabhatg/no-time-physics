"""Post-score cutoff sensitivity using the registered two-plaquette forecast."""
import csv,json,sys
from pathlib import Path
import model
load=lambda f:json.loads(Path(f+'.json').read_text())
geom=model.geom
p=load('design');c=load('calibration');rows=[]
for case in load('cases'):
    if case['free_slots']==0 or case['return_budget']<case['required_gate']:continue
    vals=[]
    for lim in (3,4,5):
        model.geom=lambda full:geom(full,lim)
        vals.append(model.score(p['kind'],case,c,'candidate'))
    rows.append([case['label'],*vals,vals[1]-vals[0],vals[2]-vals[1]])
with open('cutoff.csv','w') as f:
    w=csv.writer(f);w.writerow(['label','L3','L4','L5','L4-L3','L5-L4']);w.writerows(rows)
