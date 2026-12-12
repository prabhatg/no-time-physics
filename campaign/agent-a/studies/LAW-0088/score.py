import math,json,cases as c
A,B=json.load(open('results.json'))
def table(rows):
    for k in range(len(rows[0]['errors'])):
        e=[r['errors'][k] for r in rows]
        print(k,len(e),sum(x[0]>.01 for x in e),max(x[0] for x in e),max(x[1] for x in e))
for l in c.laws:
    print('held',l)
    table([r for r in A if r['word'] in c.held and r['law']==l])
for w in c.short+c.held:
    d=[r['errors'][0][0] for r in A if r['word']==w and r['law']=='memory']
    print(w or 'empty',d)
    if w in c.short:assert max(d)<1e-10
print('ABC mixed or opposite',[(r['law'],r['errors'][0][0]) for r in A if r['word']=='ABC' and r['law'] in ['mixed','opposite']])
for n in [1,9]:
    print('n',n)
    table([r for r in B if r['n']==n])
print('row n ignore separate joint timed1 timed9 samples shuffled')
for r in B: print(r['row'],r['n'],*[round(e[0],8) for e in r['errors']])
radius=.64*2*math.sqrt(2)*math.sqrt(2*math.log(128/.01)/c.N)
print('N',c.N,'total pairs',64*c.N,'99% simultaneous radius',radius)
