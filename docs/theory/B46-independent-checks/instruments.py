"""Independent material balance, flux yields, and uniform-star reference readouts."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from scipy.integrate import quad

def read(base,name):
    with (base/name).open() as f:return list(csv.DictReader(f))
def clock(real):
    return complex(math.cos(real),math.sin(real))
def run(experiments):
    r=experiments/'G201';materials=json.loads((r/'device.json').read_text())
    initial={c['name']:c for c in json.loads((r/'design.json').read_text())['cases']}
    sums=defaultdict(list)
    max_err=0.
    for row in read(r,'raw.csv'):
        world=row['world'];c=initial[row['case']];word=list(map(int,row['state']))
        pairs=sum(a*b for a,b in zip(word,word[1:]))
        triples=sum(a*b*d for a,b,d in zip(word,word[1:],word[2:]))
        assert (len(word),sum(word))==(len(c['initial']),c['initial'].count('1'))
        s=list(map(int,c['initial']))
        bat=c['initial_bath']-sum(a*b for a,b in zip(s,s[1:]))+pairs
        weight=math.comb(c['bath_cells'],bat)*2**pairs
        length=len(word)+sum(word)*materials['hot_extension']+pairs*materials['pair_extension']+triples*materials['triple_extension'][world]
        compliance=sum(1/(materials['hot_stiffness'] if bit else materials['cold_stiffness']) for bit in word)
        obs=float(row['right_rod_mark'])-float(row['left_rod_mark'])
        diff=max(abs(obs-length),abs(float(row['loaded_right'])-length-.08*compliance))
        max_err=max(max_err,diff); assert diff<1e-9
        sums[row['case'],world].append((weight,float(row['probability']),length,compliance))
    matched={}
    for k,v in sums.items():
        z=sum(w for w,*_ in v)
        assert max(abs(w/z-p) for w,p,l,c in v)<1e-10
        mean=sum(w*l/z for w,p,l,c in v)
        comp=sum(w*c/z for w,p,l,c in v)
        matched[k]=dict(mean_span=mean,loaded_span=mean+.08*comp,compliance=comp,
                        span_variance=sum(w*(l-mean)**2/z for w,p,l,c in v))
    for row in read(r,'observations.csv'):
        p=matched[row['case'],row['world']][row['observable']]
        assert abs(float(row['real'])-p)<1e-9
    print('G201', sum(map(len,sums.values())), 'raw states; max end balance error',max_err)
    # Uniform GR fluid: Schwarzschild interior. Integrate only the independent analytic potential.
    r=experiments/'G203'
    for row in read(r,'instrument.csv'):
        if row['world']!='uniform':continue
        c,x,obs=row['key'].split('/');c=float(c);x=float(x);u=math.sqrt(1-2*c);k=math.sqrt(2*c)
        if obs=='rod_excess':
            exact=(math.asin(k)-math.asin(k*x))/k;reported=float(row['real'])+1-x;unit=4096
        else:
            def optical(v):
                a=math.sqrt(1-2*c*v**2)
                return 2*u/(a*(3*u-a)/2)
            exact=quad(optical,x,1)[0];reported=float(row['real'])+2*(1-x);unit=65536
        assert round(unit*exact)==round(unit*reported),(row,exact,reported)
    print('G203 8 analytical uniform-star readings checked to the published quantization unit.')
    r=experiments/'T140'
    for row in read(r,'instrument.csv'):
        if row['world'] not in ('uniform','uniform-pressure'):continue
        c,x,obs=row['key'].split('/');c=float(c);x=float(x);u=math.sqrt(1-2*c);a=math.sqrt(1-2*c*x*x)
        lapse=(3*u-a)/(2*u);pr=(a-u)/(3*u-a)
        ratio=lapse*(1+.2*pr if obs=='doublet' and row['world']=='uniform-pressure' else 1)
        expected=clock((4 if obs=='doublet' else 2)*2*math.pi*(ratio-1))
        assert abs(expected-complex(float(row['real']),float(row['imag'])))<1e-9
    print('T140 16 uniform normal/pressure-sensitive proper-phase readings checked.')
    for exp in ('T135','T136','G198','G199','G200'):
        r=experiments/exp
        previous={};sums=defaultdict(lambda:[0.,0.,0.,0.])
        for row in read(r,'arrivals.csv'):
            key=(row['ring'],row['variant'],row['world'])
            atm=[float(row[f]) for f in ('home','far','massmode_plus_loss','massmode_minus_loss')]
            live=float(row['still_inside'])
            assert abs(previous.get(key,1)-live-sum(atm))<2e-10,(exp,row)
            for i,a0 in enumerate(atm):sums[key][i]+=a0
            previous[key]=live
        for key,v in sums.items(): assert abs(sum(v)+previous[key]-1)<2e-10
    print('B44 layer-by-layer charge probability and mass-loss accounting independently verified across all five experiments.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('experiments',type=Path)
    run(p.parse_args().experiments)

