"""Forward integer weights. No importing or evaluating the forecast."""
import csv
from collections import Counter
from math import comb
from functools import lru_cache

@lru_cache(None)
def propagate(kind,m,cap,pden):
    # State is site, incoming direction and accumulated B products.
    # Integrate the independent A motor using the exact binomial after absorption.
    base=2 if kind=='A' else pden
    start=Counter({(0,1,0):1,(0,-1,0):1})
    den=2*base**cap
    stop=Counter()
    fuel=Counter()
    positions=Counter()
    for used in range(1,cap+1):
        after=Counter()
        for (pos,h,marks),weight in start.items():
            for direction in (-1,1):
                flip=direction!=h
                k=marks+int(kind=='B' and flip)
                s=weight*(1 if flip or kind=='A' else base-1)
                z=pos+direction
                if abs(z)==m or used==cap:
                    hit=int(abs(z)==m)
                    w=s*base**(cap-used)
                    fuel[hit,used]+=w
                    positions[hit,z,direction]+=w
                    stop[hit,used if kind=='A' else k]+=w
                else:
                    after[z,direction,k]+=s
        start=after
    assert not start and sum(stop.values())==sum(fuel.values())==sum(positions.values())==den
    hist=Counter()
    if kind=='B':
        gain=8 if pden==2 else 24
        for (hit,k),w in stop.items():
            hist[hit,gain*k]+=w
    else:
        # There are k possible motor advances in a k-reaction trajectory.
        for (hit,k),w in stop.items():
            for plus in range(k+1):
                hist[hit,4*plus-k]+=w*comb(k,plus)*2**(cap-k)
    assert sum(hist.values())==den*(2**cap if kind=='A' else 1)
    assert all(0<=cost<=cap for _,cost in fuel)
    assert sum(w*(1+u+cap-u) for (_,u),w in fuel.items())==den*(1+cap)
    return dict(reading=hist,fuel=fuel,position=positions)

def run():
    with open('raw.csv','w') as f:
        write=csv.writer(f,lineterminator='\n').writerow
        write(['route','clock','variable','hit','value','heading','integer_mass'])
        for r in csv.DictReader(open('cases.csv')):
            for t in 'AB':
                m=int(r['L'])//(1 if t=='A' else 2)
                data=propagate(t,m,int(r['cap'+t]),2 if t=='A' else int(r['pden']))
                for obs,hist in data.items():
                    for key,val in sorted(hist.items()):
                        write([r['route'],t,obs,key[0],key[1],key[2] if len(key)==3 else '',val])
if __name__=='__main__': run()
