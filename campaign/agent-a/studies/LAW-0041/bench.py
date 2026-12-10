"""Exact simulated actuator, independent endpoint reader and magnetic counts."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import csv

def sectors(swapped):
    # Trace out the removed slots of a symmetric spin block. Its remaining
    # symmetric subspace has one vector at each allowed doubled magnetization.
    m=4-sum(swapped)
    levels=Counter(range(-m,m+1,2))
    for exchange in swapped:
        if exchange:
            new=Counter()
            for z,mult in levels.items():
                new[z-1]+=mult
                new[z+1]+=mult
            levels=new
    # Peel off multiplets from highest weight down.
    dim=sum(levels.values())
    out=Counter()
    while +levels:
        high=max(+levels)
        q=levels[high]
        out[high]=Q(q*(high+1),dim)
        for z in range(-high,high+1,2):
            levels[z]-=q
            assert levels[z]>=0
    assert sum(out.values())==1
    return out

def admit(slots,spin2):
    m={0:1}
    for i in range(slots):
        t=Counter()
        for a,w in m.items():
            for b in range(-spin2,spin2+1,2):
                t[a+b]+=w
        m=t
    return Q(max(m)+1,sum(m.values()))

def issue(arm,bits,n,mass):
    end=0
    exchanged=[]
    for i,b in enumerate(bits):
        end+=13 if b else 10
        exchanged.append(b if i!=3 or not arm.endswith('_slip') else 0)
    a,b=admit(n,2),admit(4,1)
    arrivals=a*b
    channels=sectors(exchanged)
    hit=Q()
    for j,prob in channels.items():
        dims=range(abs(2*n-j)+1,2*n+j+2,2)
        if 1 in dims:
            hit+=arrivals*prob/sum(dims)
    wasted=n+4+2+sum(bits)+b*sum(exchanged)+arrivals
    unused=4-sum(bits)+4-b*sum(exchanged)+1-arrivals
    assert wasted+unused==n+4+2+4+4+1
    return dict(arm=arm,n=n,mask=''.join(map(str,bits)),exchanges=''.join(map(str,exchanged)),
                mass=mass,span=end,admitA=a,admitB=b,arrived=arrivals,
                spin0=channels[0],spin1=channels[2],spin2=channels[4],
                silent=arrivals-hit,hit=hit,miss=1-hit,gap=n-2,waste=wasted,unused=unused)

def write(name,rows):
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

if __name__=='__main__':
    data=[]
    gauges=[]
    for arm in ('even','odd','fair','even_slip','odd_slip'):
        for n in (1,2):
            rows=[]
            for start in ((0,1) if arm=='fair' else (int(arm.startswith('odd')),)):
                for abc in product((0,1),repeat=3):
                    state=start
                    for b in abc:
                        state^=b
                    rows.append(issue(arm,abc+(state,),n,Q(1,16 if arm=='fair' else 8)))
            data.extend(rows)
            for e in (-1,0,1):
                for kind in ('fine','coarse'):
                    bins=Counter()
                    for row in rows:
                        mark=row['span']+e
                        bins[mark if kind=='fine' else (mark-39)//6]+=row['mass']
                    for mark,p in sorted(bins.items()):
                        gauges.append(dict(arm=arm,n=n,offset=e,reader=kind,mark=mark,mass=p))
    write('masks.csv',data)
    write('stage.csv',gauges)
    print(len(data),'mask/clock cells,',len(gauges),'nonempty instrument bins')
