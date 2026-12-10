"""Geometric benchmark, separately from the count reader. Exact units c=1."""
from fractions import Fraction as F
import csv
from collections import defaultdict

def write(name,data):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
        w.writeheader()
        w.writerows(data)

def add(a,b):return a[0]+b[0],a[1]+b[1]
def boost(p,v):
    # v is a local four-vector. Transform to the home ledger.
    E={0:12,9:15,16:20}[abs(p)]
    assert E**2-p**2==144
    return (E*v[0]+p*v[1])/F(12),(p*v[0]+E*v[1])/F(12)
def pair(p,q,sign):
    # A finite cartridge of excitation 2q releases a signal and a waste ray.
    pump=boost(p,(2*q,0))
    a=boost(p,(q,sign*q))
    b=boost(p,(q,-sign*q))
    assert add(a,b)==pump and a[0]==abs(a[1]) and b[0]==abs(b[1])
    return pump,a,b

def capture(p,ray):
    # Supply a counterpropagating auxiliary from an independent local cartridge.
    q,j=boost(-p,ray)
    pump,other,waste=pair(p,q,-1 if j>0 else 1)
    sink=boost(p,(2*q,0))
    assert add(ray,other)==sink
    return pump,sink,waste,q

def account(start,p1,p2,gate,received,sign):
    pump,ray,waste=pair(p1,6,sign)
    vertices=1
    store=sink=(0,0)
    seen='-'
    if gate:
        cost,store,lost,q=capture(0,ray)
        pump=add(pump,cost);waste=add(waste,lost);vertices+=2
        if received:
            before,again,lost=pair(0,q,sign)
            assert before==store and again==ray
            store=(0,0)
            waste=add(waste,lost);vertices+=1
    if received:
        cost,sink,lost,seen=capture(p2,ray)
        pump=add(pump,cost);waste=add(waste,lost);vertices+=2
    assert pump==add(store,add(sink,waste))
    return dict(**start,home_ray_E=ray[0],local_hit_E=seen,vertices=vertices,
                supply_E=pump[0],supply_P=pump[1],waste_E=waste[0],waste_P=waste[1],
                absorbed_E=sink[0],absorbed_P=sink[1],stored_E=store[0],stored_P=store[1])

def run(row):
    tag=row['case']
    D,M,slow,gate=[int(row[k]) for k in ('D','M','slow','gate')]
    E,P,rail={2:(15,9,3),3:(20,16,4)}[D]
    assert E*E-P*P==144
    v=F(P,E)
    slope=F(12,E)*(F(3,4) if slow else 1)
    stop=rail*M
    for offset in (-1,0,1):
        stages.append(dict(case=tag,zero=offset,ref=offset+10,stop=offset+stop))
    turning=stop/v
    end=turning+stop/v
    assert (end*slope).denominator==end.denominator==1
    # Elastic exchange with an incoming body of equal mass at the stop.
    a,b=(E,P),(E,-P)
    assert add(a,b)==add(b,a)
    H,X=int(end),int(slope*end)
    routes.append(dict(case=tag,H=H,X=X,A=slope*turning,E=E,P=P,
                       delta_P=b[1]-a[1],counter_delta=a[1]-b[1]))
    for way,n in [('H2X',H),('X2H',X)]:
        prev=0
        for i in range(1,n+1):
            key=dict(case=tag,way=way,i=i)
            if way=='H2X':
                # Right ray z=t-release intersects z=vt or z=2*stop-vt.
                release=max(i,2*i if i<=12 else F(8*i+120,9)) if gate else i
                enter=F(i)
                leave=release
                p1=0
                sign=1
                p2=None
                if release>end:
                    physical=stamp='-'
                    ok=False
                else:
                    t=release/(1-v)
                    if t<=turning:p2=P
                    else:
                        t=(release+2*stop)/(1+v)
                        assert turning<t<=end
                        p2=-P
                    physical=stamp=t*slope
                    ok=True
            else:
                # A left-going ray intersects the home line after traversing z(t).
                release=F(i)
                t=release/slope
                z=v*t if t<=turning else stop-v*(t-turning)
                assert 0<=z<=stop
                physical=t+z
                stamp=max(physical,3*i if i<=36 else 108+F(i-36,3)) if gate else physical
                ok=stamp<=end
                p1=P if t<=turning else -P
                p2=0
                sign=-1
                enter=physical
                leave=stamp
            assert enter<=leave
            if gate and enter<leave:
                occupancy[tag].append((enter,1))
                if leave<=end:occupancy[tag].append((leave,-1))
            if ok:
                assert stamp>prev
                prev=stamp
            records.append(dict(**key,release=release,physical=physical,stamp=stamp,received=int(ok)))
            public.append(dict(**key,dial=stamp if ok else '-'))
            energy.append(account(key,p1,p2,gate,ok,sign))
    # Simultaneous entries counted before releases, a conservative capacity.
    count=peak=0
    for t,change in sorted(occupancy[tag],key=lambda v:(v[0],-v[1])):
        count+=change;peak=max(peak,count)
        assert count>=0
    items=[r for r in energy if r['case']==tag]
    assert count==sum(r['stored_E']>0 for r in items)
    totals={k:sum(r[k] for r in items) for k in ('vertices','supply_E','supply_P','waste_E','waste_P',
        'absorbed_E','absorbed_P','stored_E','stored_P')}
    summary.append(dict(case=tag,issued=len(items),peak=peak,pending=count,**totals))

if __name__=='__main__':
    records=[];public=[];routes=[];stages=[];energy=[];summary=[]
    occupancy=defaultdict(list)
    with open('cases.csv') as f:
        for entry in csv.DictReader(f):run(entry)
    for name,data in [('pulses',records),('dial',public),('routes',routes),('rail',stages),
                      ('energy',energy),('ledger',summary)]:write(name,data)
    print(len(records),'issued signals and',sum(x['vertices'] for x in energy),'balanced local vertices.')
    print(sum(1-r['received'] for r in records),'signals in storage at reunion.')
