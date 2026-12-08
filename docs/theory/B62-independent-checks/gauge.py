"""Recompute gauge divergence and energies at the actually stopped vertex."""
import argparse,csv,gzip
from collections import Counter,defaultdict
from pathlib import Path
from residence import write
def records(d):
    with gzip.open(d,'rt') as f:yield from csv.DictReader(f)
def graph(n):
    return ([(0,1,1),(0,2,2)]+[(a+1,b+3,1+(2*a+b)%3) for a in range(2) for b in range(n)]+
            [(3+b,0,(2,1,3)[b]) for b in range(n)]+[(0,n+3,1),(n+3,0,2)])
def main():
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path);a=p.parse_args();out=[]
    for e in ['T175','T176','G238','G239','G240']:
        d=a.experiments/e
        sums=defaultdict(Counter)
        for r in records(d/'fine.csv.gz'):
            key=r['graph'],r['variant'],r['world'];n=2 if key[0]=='four_paths' else 3
            ed=graph(n);E=list(map(int,r['links'].split(',')));ch=int(r['channel']);tag=r['terminal'];step=int(r['encounter_or_stage'])
            div=[0]*(n+4);en=0.
            for x,(i,j,w) in zip(E,ed):
                div[i]+=x;div[j]-=x;en+=w*x*x/2
            loc=ed[ch][0] if tag=='blocked' else ed[ch][1] if tag.startswith('lost_') else 3+ch if tag=='side' and step==1 else 0
            assert all((x-(i==loc)+(i==0))%5==0 for i,x in enumerate(div))
            vals=[float(r[k]) for k in ('bank','field','work_export','heat_export','retained_latch')];mass=float(r['mass'])
            assert en==vals[1] and min(vals)>=0 and sum(vals)==float(r['initial_total']) and mass>=0
            acc=sums[key];acc['mass']+=mass;acc['rows']+=1;acc[tag]+=mass
        for r in records(d/'visits.csv.gz'):sums[r['graph'],r['variant'],r['world']][r['event']]+=float(r['mass'])
        for key,acc in sorted(sums.items()):
            home=acc['work']+acc['heat']+acc['retained']
            assert abs(acc['mass']-1)<1e-8 and abs(acc['incident']-acc['miss']-home)<1e-8
            out.append(dict(experiment=e,graph=key[0],variant=key[1],world=key[2],terminal_rows=acc['rows'],
                            mass=acc['mass'],captures=home,missed_returns=acc['miss'],no_capture=1-home,
                            work=acc['work'],wall_heat=acc['heat'],retained=acc['retained']))
    write(a.output,out)
if __name__=='__main__':main()
