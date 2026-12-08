"""Infer each material clock from ordered on-board counts and recompute original launch stopping masses."""
import argparse
import cmath
import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from residence import write
def gz(p):
    with gzip.open(p,'rt') as f:return list(csv.DictReader(f))
def phase(v):return math.atan2(v[1],v[0])
def main():
    p=argparse.ArgumentParser();p.add_argument('experiment',type=Path);p.add_argument('output',type=Path);a=p.parse_args();d=a.experiment
    obs={(r['sid'],int(r['grant'])):r for r in gz(d/'reunions.csv.gz')}
    trails=defaultdict(list)
    for r in gz(d/'pickup.csv.gz'):trails[r['sid']].append(r)
    cal=json.loads((d/'short-records.json').read_text());rf=phase(cal['free']['ref'])
    az=phase(cal['free']['rotor'])/rf;bz=phase(cal['free']['spin'])/rf
    bx=phase(cal['field']['transverse_alone'])/cal['field']['reference_advance']
    ra=cal['impact']['rotor_kick'];rk=cal['impact']['spin_kick'];out=defaultdict(lambda:defaultdict(float))
    for sid,events in trails.items():
        world,route,mat=obs[sid,1]['world'],obs[sid,1]['route'],obs[sid,1]['material']
        for dense in (True,False):
            x=np.array([1.,0,0]);za=1+0j;g=0;n=0;un=0.;arm=False;p0,p1=1.,0.;nvisit=0
            tag='dense' if dense else 'endpoint';rec=out[world,route,mat,tag]
            for r in events:
                kind=r['kind']
                if kind=='slider':kind='out' if int(r['d1'])>int(r['d0']) else 'back'
                ticks=int(r['end'])-int(r['begin']);edges=r['edges']
                assert all((int(j)-int(i))%4==1 for i,j in zip(edges,edges[1:]))
                if dense:
                    turns=round((len(edges)*1024-ticks)/4096)
                    advance=(ticks+4096*turns)*2*math.pi/4096
                else:advance=(ticks%4096)*2*math.pi/4096
                assert advance>=-1e-12
                if kind=='kick':
                    delta=int(r['impulse']);za*=cmath.exp(1j*ra*abs(delta))
                    v=[rk*delta,0.,0.]
                else:
                    za*=cmath.exp(1j*az*advance)
                    transverse=bx*(1.2 if world=='alloy' and mat=='C' else 1.)
                    k=[transverse*(kind=='out'),transverse*(kind=='back'),bz]
                    if world=='reversed':k[0],k[1]=k[1],k[0]
                    v=np.array(k)*advance
                x=Rotation.from_rotvec(v).apply(x)
                if kind!='grant':continue
                g+=1;row=obs[sid,g];weight=float(row['weight']);j=int(r['who'])
                if arm:
                    fire=.62*p1;p0,p1=.3*p0,.7*p0+.38*p1
                else:fire=0.
                arm|=(j==0);nvisit+=j==0
                home=fire*.81*(j==0);stop=fire+((p0+p1) if g==8 else 0)
                assert abs(stop-float(row['stop']))<2e-11 and abs(home-float(row['home_mass']))<2e-11
                rec['stopped']+=weight*stop;rec['home']+=weight*home;rec['missed']+=weight*(stop*nvisit-home)
                if not home:continue
                err=max(abs(za-complex(float(row['ax']),float(row['ay']))),
                        abs(complex(x[0],x[1])-complex(float(row['bx']),float(row['by']))),abs(x[2]-float(row['bz'])))
                rec['max_error']=max(rec['max_error'],err);rec['eligible_histories']+=1;rec['pairs_failing']+=err>=.01
                rec['failed_capture_mass']+=weight*home*(err>=.01)
    rows=[]
    for (w,r,m,tag),s in sorted(out.items()):
        assert abs(s['stopped']-1)<1e-10
        rows.append(dict(world=w,route=r,material=m,readout=tag,**s))
    write(a.output,rows)
if __name__=='__main__':main()
