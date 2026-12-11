"""Post-score audit by state multiplicities, independent of path recursion."""
from collections import Counter
import csv
def count(n,dark):
    # aggregate equal states at each depth
    frontier=Counter({(n,0,0,0,''):1})
    terminals=Counter()
    while frontier:
        new=Counter()
        for (f,x,w,h,s),mult in frontier.items():
            if x<2 and not f:
                terminals[n,x,w,h,3*len(s),s]+=mult
            if x<=3 and f>0:
                new[f-1,x+2,w+1,h,s]+=mult
            if x>=2:
                new[f,x-2,w-1,h+2,s]+=mult
            if x>=3:
                for label in (['L','D'] if dark else ['L']):
                    new[f,x-3,w,h,s+label]+=mult
        frontier=new
    return terminals
for kind in ('clean','bypass','neighbour'):
    actual=Counter()
    groups={}
    seen=set()
    with open('observations.csv') as f:
        for row in csv.DictReader(f):
            if row['kind']!=kind:
                continue
            n,x,w,h,q,b,l=[int(row[z]) for z in 'fuel X winding brake drain bright span'.split()]
            s=row['strip']
            key=n,row['path']
            assert key not in seen
            seen.add(key)
            actual[n,x,w,h,q,s]+=1
            if kind=='neighbour':
                p=len(s)
                runs=sum(bool(t) for t in s.split('L'))
                assert l==90+p+runs
                groups.setdefault((n,x,w,h,q,l),set()).add(b)
    assert actual==sum((count(n,kind!='clean') for n in (0,1,2,3,5,7,9)),Counter())
    for (n,x,w,h,q,l),values in groups.items():
        p=q//3
        r=l-90-p
        assert values==({p} if r==0 else set(range(r-1,p-r+1)))
    print(kind,len(seen),'unique words,',len(actual),'distinct endpoints,',len(groups),'cluster bounds checked')
