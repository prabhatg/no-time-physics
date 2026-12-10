"""Independent backward counting and unwrapped reachability. No forward-device imports."""
import csv, json, math
from collections import Counter
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def e(p,d):
    return 0 if not p else min((d-k*p)**2 for k in range(d//p-1,d//p+3))

def allowed(p,a,b,d,s):
    return e(p,d+s)-e(p,d)<=(a if s==3 else b)

def check_table(name,rule,report):
    p,qa,qb=rule
    ways={}
    counts=Counter()
    totals=Counter()
    with open('classes/'+name+'.csv') as f:
        next(f)
        for row in csv.reader(f):
            l,r,x,y,a,b,h,v,m=map(int,row)
            s,t=17-l,25-r
            d=3*a-2*b
            assert (a+x,b+y)==(s,t) and v==e(p,d) and h+v==qa*s+qb*t
            assert (s,t,a,b) not in ways and min(l,r,x,y,a,b,h,v)>=0
            n=int(s+t==0)
            # Possible last reactions: A accepted, A blocked, B accepted, B blocked.
            if allowed(*rule,d-3,3): n+=ways.get((s-1,t,a-1,b),0)
            if not allowed(*rule,d,3): n+=ways.get((s-1,t,a,b),0)
            if allowed(*rule,d+2,-2): n+=ways.get((s,t-1,a,b-1),0)
            if not allowed(*rule,d,-2): n+=ways.get((s,t-1,a,b),0)
            assert n==m>0
            ways[s,t,a,b]=m
            counts[s,t]+=m
            totals['classes']+=1
            totals['words']+=m
            totals['both_exhausted']+=m*(l+r==0)
            totals['with_refusal']+=m*(x+y>0)
            totals['max_gap_twelfths']=max(totals['max_gap_twelfths'],abs(d))
            totals['outside_quarter']+=m*(abs(d)>3)
            if (a%4,b%6)==(0,0):
                totals['returns']+=m
                totals['unequal']+=m*(d!=0)
                if a*b:
                    totals['positive_returns']+=m
                    totals['positive_unequal']+=m*(d!=0)
    assert all(counts[i,j]==math.comb(i+j,i) for i in range(18) for j in range(26))
    assert dict(totals)==report
    print(name,'inverse classes and 468 binomial checks verified',len(ways))

rules=dict(nominal=(12,14,11),hotA=(12,15,11),hotB=(12,14,16),alias=(6,14,11),apart=(0,14,11))
for name,r in json.load(open('totals.json')).items():
    check_table(name,rules[name],r)

def pathcheck(rule,word):
    d=0
    for c in word:
        step={'A':3,'B':-2}[c]
        assert allowed(*rule,d,step)
        d+=step
    assert word.count('A')%4==word.count('B')%6==0 and d!=0

def minimum(rule,positive,maxlen):
    # Direct recursion on possible final accepted counts.
    can={(0,0)}
    for n in range(1,maxlen+1):
        for a in range(n+1):
            b=n-a
            d=3*a-2*b
            if ((a-1,b) in can and allowed(*rule,d-3,3)) or ((a,b-1) in can and allowed(*rule,d+2,-2)):
                can.add((a,b))
                if a%4==b%6==0 and d and (not positive or a*b):
                    return n

tables={}
for row in list(csv.reader(open('potentials.csv')))[1:]:
    a,b,i,j,v=map(int,row)
    tables.setdefault((a,b),{})[i,j]=v
grid=list(csv.DictReader(open('grid.csv')))
assert len(grid)==362 and len(tables)==72
allrules=set()
for row in grid:
    rule=p,a,b=tuple(int(row[k]) for k in ('period','QA','QB'))
    allrules.add(rule)
    bounded=int(row['bounded'])
    assert bounded==int(p==12 and a<=14 and b<=15)
    if bounded:
        table=tables[a,b]
        assert table[0,0]==0 and len(table)==int(row['states'])
        for (i,j),d in table.items():
            assert d%12==(3*i-2*j)%12 and -4<=d<=3
            assert allowed(*rule,d,3) or allowed(*rule,d,-2)
            if allowed(*rule,d,3): assert table[(i+1)%4,j]==d+3
            if allowed(*rule,d,-2): assert table[i,(j+1)%6]==d-2
        if (a,b)==(14,11): assert max(map(abs,table.values()))==3
    else:
        for key in ('shortest','positive'):
            word=row[key]
            pathcheck(rule,word)
            if key=='positive': assert set(word)==set('AB')
            assert len(word)==minimum(rule,key=='positive',len(word))
assert len(allrules)==362
print('verified 72 potentials, 290 pairs of shortest witnesses')
