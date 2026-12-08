"""Extract B47 short-contact and B48 signed junction calibrations without held readings."""
import argparse
import csv
import json
import math
from pathlib import Path

def extract(b47,b48):
    contact=json.loads(b47.read_text());out={}
    for sym,key in [('p','left'),('q','right')]:
        r=contact[key];p=r['hits']/r['tries'];out[sym]=p;out[sym+'_sigma']=math.sqrt(p*(1-p)/r['tries'])
    with b48.open() as f:rows=list(csv.DictReader(f))
    assert [r['setting'] for r in rows]==['single','plus','minus']
    v=[int(r['accepted_port1'])/int(r['launches']) for r in rows]
    c=1-4.5*v[0];s=1.5*(v[1]-v[2]);den=s*s+c*c
    jac=[4.5*s/den,1.5*c/den,-1.5*c/den]
    out['theta']=math.atan2(s,c)
    out['theta_sigma']=math.sqrt(sum(j*j*p*(1-p)/int(r['launches']) for j,p,r in zip(jac,v,rows)))
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('contact',type=Path);p.add_argument('junction',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();a.output.write_text(json.dumps(extract(a.contact,a.junction),indent=2,sort_keys=True)+'\n')
