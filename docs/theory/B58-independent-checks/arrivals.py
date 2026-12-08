"""Reconstruct stopping, missed returns, captured clocks and work using a two-state urn."""
import argparse
import csv
import itertools
from collections import defaultdict
from pathlib import Path
from predict import write

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))

def main():
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    rows=[]
    for eid in ('T167','T168','T169','G231','G232'):
        d=args.experiments/eid
        seeds=defaultdict(list)
        for r in read(d/'grants.csv'):
            seeds[r['world'],r['route'],r['seed']].append(r)
        raw={(r['world'],r['route'],int(r['receipt'])):r for r in read(d/'raw.csv')}
        recon=defaultdict(lambda:defaultdict(float))
        for (world,route,seed),records in seeds.items():
            p0,p1=1.,0.;armed=False;entries=0
            last=None
            assert len(records)==8
            for rec in sorted(records,key=lambda r:int(r['grant'])):
                j,who=int(rec['grant']),int(rec['who'])
                grant=float(rec['clock']);incoming=float(rec['p']);home=float(rec['prior'])
                assert (float(rec['landP']) if who==0 else float(rec['landS']))<=grant
                arrivals=list(map(float,(rec['landP'],rec['landS'])))
                assert arrivals[who]>=0
                eligible=[i for i,t in enumerate(arrivals) if t>=0]
                piston_time=(last[0]+6/abs(last[1])) if last else 0
                assert abs(grant-max(min(arrivals[i] for i in eligible),piston_time))<1e-9,(rec,eligible,piston_time)
                if len(eligible)==2:
                    assert all(arrivals[i]<=grant for i in eligible)
                    force=3*(abs(float(rec['qP']))-abs(float(rec['qS'])))+(1 if home>0 else -1)
                    if world=='fifo' and arrivals[0]!=arrivals[1]:
                        winner=min(eligible,key=lambda i:arrivals[i])
                    else:winner=int(force<0)
                    assert who==winner
                assert abs(float(rec['delta'])-(home-incoming))<1e-9
                last=grant,incoming
                fire=p1/6 if armed else 0
                if armed:p0,p1=(4*p0+5*p1)/6,p0/3
                armed|=(who==0);entries+=who==0
                left=p0+p1 if j==8 else 0
                stop=fire+left
                h=.81*fire*(who==0);b=.81*fire*(who==1)
                weight=float(rec['weight']);rain=float(rec['rain']);teeth=int(rec['teeth'])
                vals=dict(home=h,bypass=b,blank=fire-h-b,timeout=left,read=fire,
                          entries=entries*stop,missed=entries*stop-h,
                          missed_launches=(entries>0)*stop-h,spring=teeth*stop,rain=rain*stop,
                          retained=.75*teeth*stop,spill=.25*teeth*stop)
                for axis in ('ax','ay','bx','by'):vals[axis]=h*float(rec[axis])
                for k,v in vals.items():recon[world,route,j][k]+=weight*v
        for world,route in sorted(set((w,r) for w,r,_ in seeds)):
            keys=[(world,route,j) for j in range(1,9)]
            err=max(abs(v-float(raw[key][k])) for key in keys for k,v in recon[key].items())
            assert err<2e-9,(eid,world,route,err)
            def s(k):return sum(recon[key][k] for key in keys)
            total=sum(s(k) for k in ('home','bypass','blank','timeout'))
            assert abs(total-1)<1e-10
            rows.append(dict(experiment=eid,world=world,route=route,total_mass=total,home_per_launch=s('home'),
                             no_home_per_launch=1-s('home'),home_encounters=s('entries'),missed_encounters=s('missed'),
                             reached_but_no_home=s('missed_launches'),released_work=s('spring'),
                             retained_work=s('retained'),spill_heat=s('spill'),max_bin_error=err))
    write(args.output,rows)
if __name__=='__main__':main()
