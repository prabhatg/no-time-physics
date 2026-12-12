import json
data,stats=json.load(open('results.json'))
print(stats)
def show(rows,k=0):
    e=[r['errors'][k] for r in rows]
    top=max(rows,key=lambda r:r['errors'][k])
    print(len(e),sum(x>.01 for x in e),max(e),max(r['port_errors'][k] for r in rows),top['device'],top['word'])
show([r for r in data if r['gap']==1])
d=[r for r in data if r['gap']==2]
for i in range(5):show([r for r in d if r['accepted'][i]])
for geo in ('space','plane'):
    for m in ('Direct','Opposite','Disorder','ReverseTag'):
        rows=[r for r in d if r['device'][0]==geo and r['device'][2]==m]
        print(geo,m,{sum(r['accepted']) for r in rows},end=' ')
        show(rows)
        if m=='Direct':show(rows,1)
        if m=='Opposite':show(rows,2)
for i in [1,2]:show(d,i)
