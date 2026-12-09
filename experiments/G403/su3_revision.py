"""Registered secondary test of the failed B121 representation window."""
import csv,json,math
from pathlib import Path
from plaquette import propagate
from suiteio import writecsv
def cases():
    yield 'angled_short',[(.87,-.28,.91),(1.43,.63,1.13),(1.06,-.44,.89)]
    yield 'hard_return',[(1.51,-.78,1.32),(.82,.36,.99),(1.29,-.89,1.25),(.95,.31,.78)]
    yield 'opposite_kicks',[(1.77,.77,1.23),(1.41,-.77,1.08),(1.18,.52,.84)]
def forecast():
    p=json.loads(Path('su3-calibration.json').read_text())['value']
    k=-math.asin(2*p-1)/(4/3)
    rows=[]
    for n,s in cases():
        for c in ('ramsey','work'):
            rows.append([n,c,propagate(6,s,c,kappa=k),propagate(4,s,c,kappa=k)])
    writecsv('su3-forecast.csv',['case','readout','cutoff6','cutoff4'],rows)
def score():
    frozen={(r['case'],r['readout']):(float(r['cutoff6']),float(r['cutoff4'])) for r in csv.DictReader(open('su3-forecast.csv'))}
    out=[]
    for n,s in cases():
        for c in ('ramsey','work'):
            y=propagate(10,s,c,True)
            ref=propagate(11,s,c,True)
            a,b=frozen[n,c]
            out.append([n,c,a,b,y,a-y,b-y,abs(ref-y)])
    writecsv('su3-paths.csv',['case','step','beta','orientation_rad','duration'],[[n,i+1,*v] for n,s in cases() for i,v in enumerate(s)])
    writecsv('su3-revision.csv',['case','readout','expanded','old','cutoff10','expanded_error','old_error','reference_10_to_11'],out)
