"""Separate integer oracle using positions of cuts, plus exact modular rank."""
import json,csv
from device import route, rules
from math import cos,pi,sin

result=json.load(open('result.json'))
for i,rule in enumerate(rules):
    a=result[rule]
    assert a['misses']==[8192*(i==1)]*3
    assert a['ABC']==[4,16 if i==1 else 8,12]
    assert a['initial15_minus_initial0']==[4*(i==2)*q for q in range(1,4)]
    assert [a[k] for k in ('legacy_reset_fail','ordered_reset_fail','every_input_empty_first_fail')]==[0,6*(i==1),6*(i==1)]
    for m in range(17):
        for n in range(17):
            assert route(rule,m,[n])==((m+n)%17,(n+4*((i==2 and m+n>=17) or (i==1 and m==n==2)))%17)
            if i!=1:
                assert route(rule,m,[n])==route(rule,m,[1]*n)
count=0
with open('streams.csv') as f:
    for row in list(csv.reader(f))[1:]:
        n,lo,hi,*actual=map(int,row)
        assert count==(1<<(n-1))-1+lo and lo<=hi<1<<(n-1)
        for mask in range(lo,hi+1):
            cuts={k for k in range(1,n) if mask>>(n-1-k)&1}|{n}
            hit=2 in cuts and 3 not in cuts and 4 in cuts
            assert actual==[0]*3+[4*hit,8*hit,12*hit]+[0]*3
            count+=1
assert count==65535
rows=list(csv.DictReader(open('links.csv')))
saved={(a['rule'],*map(int,[a[k] for k in ('q','memory','N','x')])):a for a in rows}
assert len(saved)==len(rows)
tests=0
for rule in rules:
    for m in range(17):
        for n in range(2,17):
            def kick(x):
                return 4*((m==2 and x==2)+((m+x)%17==2 and n-x==2))
            for x in range(n):
                for q in (1,2,3):
                    tests+=1
                    d=(q*(kick(x+1)-kick(x)))%17 if rule=='kick' else 0
                    a=saved.pop((rule,q,m,n,x),None)
                    if a is None:
                        assert d==0
                        continue
                    assert int(a['residue_R_minus_L'])==d
                    dark=(1-cos(2*pi*d/17))/2
                    for k,v in [('dark',dark),('work',dark/2),('quadrature',sin(2*pi*d/17))]:
                        assert abs(float(a[k])-v)<1e-10
assert not saved
print(count,'streams per rule and clock,',tests,'link measurements verified')

def rank(links):
    pivots={}
    for n,x in links:
        row={(n,x+1):1}
        if x: row[n,x]=16
        while row:
            p=min(row)
            if p not in pivots:
                pivots[p]={k:(v*pow(row[p],-1,17))%17 for k,v in row.items()}
                break
            f=row[p]
            for k,v in pivots[p].items():
                row[k]=(row.get(k,0)-f*v)%17
                if not row[k]: del row[k]
    return len(pivots)
ordered=[(n,x) for n in range(2,17) for x in range(n-1)]
empty=[e for e in ordered if e[1]==0]
old=set(empty)|{(16,x) for x in range(8)}|{(15,x) for x in range(7)}
assert rank(empty)==15 and rank(ordered)==120
assert all(rank(ordered[:i]+ordered[i+1:])==119 for i in range(120))
print('ranks, empty / original union / ordered / each deletion:',rank(empty),rank(old),rank(ordered),119)
