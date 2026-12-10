"""Independent inverse recurrence. No import of the forward reaction generator."""
from collections import Counter
import csv,math,json
from pathlib import Path
from itertools import product

def table(file):
    with open(file) as f:
        rows=csv.reader(f)
        next(rows)
        return [tuple(map(int,r)) for r in rows]
def inside(q):
    return min(q)>=0 and max(q)<=4
def prior_count(s,old,signs):
    # The four signed stoichiometric columns, in X Z Y order.
    cols=((-1,1,0),(0,-2,2),(1,0,-1),(0,-1,1))
    ways=0
    for i,c in enumerate(cols):
        if s[3+i]==0:continue
        for d in signs[i]:
            prev=list(s)
            prev[3+i]-=1
            prev[11+i]-=d*max(c)
            prev[:3]=[x-d*v for x,v in zip(s[:3],c)]
            if inside(prev[:3]): ways+=old.get(tuple(prev),0)
            if s[7+i] and not inside([x+d*v for x,v in zip(s[:3],c)]):
                fail=list(s)
                fail[3+i]-=1
                fail[7+i]-=1
                ways+=old.get(tuple(fail),0)
    return ways

def histories(cap,signs):
    # All word lengths, with local fuel as the only attempt limit.
    totals=Counter()
    for ns in product(*(range(v+1) for v in cap)):
        k=sum(ns)
        m=math.factorial(k)
        for n,d in zip(ns,signs):m=m//math.factorial(n)*len(d)**n
        totals[k]+=m
    return totals

with open('distribution.csv') as f:
    expected={(name,int(h),int(a),int(b)):int(c) for name,h,a,b,c in list(csv.reader(f))[1:]}
bins=Counter()
for name,report in json.load(open('totals.json')).items():
    signs=[(1,-1) if name.startswith('reverse') or i>=2 else (1,) for i in range(4)]
    cap=[3,3,3,4 if name.endswith('bypass') else 0]
    old={}
    totals=Counter()
    quantities=Counter()
    for row in table('classes/'+name+'.csv'):
        s,m=row[:-1],row[-1]
        k=sum(s[3:7])
        assert m>0 and s not in old
        assert all(0<=s[i+7]<=s[i+3]<=cap[i] for i in range(4))
        assert inside(s[:3]) and sum(s[:3])==6
        if k:
            assert m==prior_count(s,old,signs)
        else:
            assert s==(2,2,2)+(0,)*12 and m==1
        old[s]=m
        totals[k]+=m
        quantities['classes']+=1
        quantities['prefixes']+=m
        quantities['refusal_marks']+=m*sum(s[7:11])
        quantities['refused_prefixes']+=m*int(any(s[7:11]))
        if s[:3]==(2,2,2):
            a=s[11]-s[12]
            b=s[3]-s[7]-2*(s[4]-s[8])
            bins[name,k,a,b]+=m
            quantities['returns']+=m
            quantities['return_classes']+=1
            quantities['return_refused']+=m*int(any(s[7:11]))
            quantities['signed_fail']+=m*(a!=0)
            quantities['gross_fail']+=m*(b!=0)
    assert totals==histories(cap,signs) and dict(quantities)==report
    print(name,'inverse recurrence and multinomial totals verified',len(old))
assert bins==expected
