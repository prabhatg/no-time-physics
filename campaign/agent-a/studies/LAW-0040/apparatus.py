"""Tensor-product paths. No access to prediction files. Angular labels are twice j."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import csv

DESIGNS = ('ideal','bare','wide','half','swap','undo')

def fuse(a,b):
    # The magnetic state within an incoming irrep is unpolarized.
    weights={c:Q(c+1, (a+1)*(b+1)) for c in range(abs(a-b),a+b+1,2)}
    assert sum(weights.values())==1
    return weights

def carrier(size,spin,filter_on):
    paths={0:Q(1)}
    for _ in range(size):
        following=defaultdict(Q)
        for old,p in paths.items():
            for new,q in fuse(old,spin).items():
                following[new]+=p*q
        paths=dict(following)
    assert sum(paths.values())==1
    return {max(paths):paths[max(paths)]} if filter_on else paths

def commands(d):
    if d=='half':
        return [(0,Q(1,2)),(1,Q(1,2))]
    return [({'swap':1,'undo':2}.get(d,0),Q(1))]

def stored(d,B,k):
    # Slots store provenance. A surviving B subset of a symmetric state is
    # symmetric and isotropic. Recouple each independent replacement slot.
    acc=defaultdict(Q)
    for count,prob in commands(d):
        slots=list(range(k))+['s']
        for _ in range(count):
            slots[-1],slots[-2]=slots[-2],slots[-1]
        if slots[-1]=='s':
            for b,p in B.items():
                acc[b]+=prob*p
        else:
            assert list(B)==[k]
            intact=carrier(k-1,1,True)
            for j,q in fuse(max(intact),1).items():
                acc[j]+=sum(B.values())*prob*q
    assert sum(acc.values())==sum(B.values())
    return dict(acc)

def commission(d):
    # Fresh, admitted triplet at k=2 and a third unpolarized spectator.
    s=Q()
    for count,p in commands(d):
        slots=['first','last','s']
        for _ in range(count):
            slots[1],slots[2]=slots[2],slots[1]
        if slots[2]=='s':
            s+=p*fuse(1,1)[0]
        # Else the measured pair is the original triplet.
    return dict(design=d,pair_singlet=s,pass_B=sum(carrier(2,1,True).values()))

def issue(d,n,k):
    filters=d!='bare'
    A=carrier(n,2,filters)
    B=carrier(k,1,filters)
    pa,pb=sum(A.values()),sum(B.values())
    Z=stored(d,B,k)
    allowed={0,2} if d=='wide' else {0}
    hit=Q()
    ledger=[]
    for (a,p),(b,q) in product(A.items(),Z.items()):
        for j,t in fuse(a,b).items():
            mass=p*q*t
            selected=int(j in allowed)
            hit+=mass*selected
            ledger.append(dict(design=d,n=n,k=k,A2=a,B2=b,J2=j,mass=mass,hit_flag=selected))
    arrived=pa*pb
    both_fail=(1-pa)*(1-pb)
    only_A=pa*(1-pb)
    only_B=(1-pa)*pb
    silent=arrived-hit
    assert hit>=0 and silent>=0 and hit+silent+both_fail+only_A+only_B==1
    assert sum(x['mass'] for x in ledger)==arrived
    gap=Q(n)-Q(k,2)
    swaps=pb*sum(count*p for count,p in commands(d))
    # One token per click, two filter tokens, two storage tokens, one joint token.
    waste=n+k+2*int(filters)+swaps+arrived
    unused=2*int(not filters)+(2-swaps)+(1-arrived)
    assert waste+unused==n+k+5
    row=dict(design=d,n=n,k=k,gap=gap,neither=both_fail,A_only=only_A,B_only=only_B,
             arrived=arrived,silent=silent,hit=hit,miss=1-hit,
             unequal_hit=hit*int(gap!=0),negative=hit*int(gap<0),positive=hit*int(gap>0),
             expected_swaps=swaps,waste=waste,unused=unused)
    return row,ledger

def write(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

if __name__=='__main__':
    write('calibration.csv',[commission(d) for d in DESIGNS])
    data=[]
    sectors=[]
    for d,n,k in product(DESIGNS,range(1,5),range(1,9)):
        row,ledger=issue(d,n,k)
        data.append(row)
        sectors.extend(ledger)
    write('raw.csv',data)
    write('sectors.csv',sectors)
    print(len(data),'launch settings and',len(sectors),'sector branches')
