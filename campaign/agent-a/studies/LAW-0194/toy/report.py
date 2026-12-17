import csv
from collections import Counter

def rows(path):
    with open(path) as src:
        return list(csv.reader(src))[1:]

for path,idx in [('levels.csv',5),('matched.csv',6)]:
    for k in 'abc':
        a=[r for r in rows(path) if r[3]==k]
        print(path,k,len(a),min(int(r[idx]) for r in a),
              max(int(r[idx+1]) for r in a),sum(int(r[-2]) for r in a),
              sum(int(r[-1]) for r in a))
v=rows('volume.csv')
a=[r for r in rows('levels.csv') if r[3]=='c']
assert len(a)==len(v)==32 and all(x[:3]==y[:3] for x,y in zip(a,v))
print('periodic passes',sum(int(r[-1]) for r in v))
print('face,periodic verdicts',sorted(Counter((x[-2],y[-1]) for x,y in zip(a,v)).items()))
