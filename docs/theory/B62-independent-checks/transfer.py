"""Reconstruct downstream rotor and uniform-field laser readout from G237 reports and local paired pilots."""
import argparse,cmath,json,math
from collections import defaultdict
from pathlib import Path
from residence import read,write

def turn(r):return int(r['ref_turns'])+int(r['ref_subtick'])/4096
def group(r):return r['layout'],r['world'],r['launch_id']
def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('supplement',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    c=json.loads((a.source/'piston-short.json').read_text())['pickup'];pilots=read(a.supplement/'pilots.csv')
    actual={(r['layout'],r['world'],r['link'],r['instrument']):complex(float(r['real']),float(r['imag']))
            for r in read(a.supplement/'observations.csv') if r['material']=='ALL'}
    traces=defaultdict(list);marks={}
    for r in read(a.source/'crossings.csv'):
        if r['side']=='radius':traces[group(r)].append((turn(r),r['species'],float(r['signed_energy'])))
    for r in read(a.source/'piston-records.csv'):
        t=turn(r)
        if t in (0,1,2):marks[group(r),int(t)]=(int(r['encoder_count'])-c['zero_count'])/c['counts_per_rod']
    rows=[]
    for link in ('A','B'):
        paired=[r for r in pilots if r['link']==link]
        stored=sorted([r for r in paired if r['species']=='stored'],key=lambda t:float(t['source_send']))
        t0,t1=stored[0],stored[-1]
        g=(float(t1['receiver_stamp'])-float(t0['receiver_stamp']))/(float(t1['source_send'])-float(t0['source_send']))
        dt=(float(next(r['receiver_stamp'] for r in paired if r['species']=='heat' and r['source_send']==t0['source_send']))-float(t0['receiver_stamp']))/g
        out=defaultdict(lambda:[0.,0j,0j])
        for r in read(a.source/'launches.csv'):
            k=group(r);w=float(r['outcome_weight'])
            R=2*1.27;mirror=[marks[k,j] if j<turn(r) or r['outcome']=='timeout' else 0 for j in (0,1,2)]
            A=.8*(mirror[0]-2*mirror[1]+mirror[2])
            for q,s,e in traces[k]:
                t=q+(dt if s=='heat' else 0)
                if t>=2:continue
                R+=e*(2-t)*(1.9 if s=='heat' else 2.7)
                xv=lambda end:(max(0.,end-t)**2)/2
                A+=2.4*e*(1.35 if s=='heat' else .7)*(xv(2)-2*xv(1))
            z=out[k[:2]];z[0]+=w;z[1]+=w*cmath.exp(1j*R);z[2]+=w*cmath.exp(1j*A)
        for (layout,world),(weight,R,A) in sorted(out.items()):
            assert abs(weight-1)<1e-10
            for inst,x in [('rotor',R),('atom',A)]:
                err=abs(x-actual[layout,world,link,inst]);assert err<.01
                rows.append(dict(layout=layout,world=world,link=link,relative_delay=dt,mass=weight,
                                 instrument=inst,real=x.real,imag=x.imag,held_error=err))
    write(a.output,rows)
if __name__=='__main__':main()
