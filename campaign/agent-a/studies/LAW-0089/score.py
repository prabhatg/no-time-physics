import json
import numpy as np
from timed import error
import cases as c
direct=json.load(open('direct.json'))
locked=json.load(open('locked.json'))
rows=[r['rows'] for r in direct]
print('max refinement',max(r['refinement'] for r in direct))
print('max remaining',max(abs(z['residual']) for s in rows for z in s))
for v in locked[0]:
    print(v)
    for keys in [None,['F'],['first'],['ordered'],['work_deficit'],['impulse'],['heat']]:
        e=[error(x,y[v],keys) for x,y in zip(rows,locked)]
        print(keys,max(e),sum(t>.01 for t in e))
print('twin, max first, max signed component, isolated error, W V T first slow, W V T first fast, triple magnitude')
for i in range(0,16,2):
    a,b=rows[i:i+2]
    def gaps(k):return max(np.linalg.norm(np.subtract(x[k],y[k])) for x,y in zip(a,b))
    print(i//2,*[round(gaps(k),9) for k in ['first','ordered']],
          error(a,b,[k for k in a[0] if k not in ['residual','first','ordered']]),
          *[round(r['first'],6) for r in a+b],round(abs(np.prod([complex(*r['F']) for r in a])),9))
for k in ['hit','impulse','kinetic','store','heat','onsite','first']:
    y=[r[k] for x in rows for r in x]
    print(k,min(y),max(y))
print('max excess bin',max(abs(u) for x in rows for r in x for u in r['work_deficit']))
print('max closure',max(abs(sum(r['work_deficit'])) for x in rows for r in x))
