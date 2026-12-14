import json
import numpy as np
from itertools import product
from collections import defaultdict
from hidden import calibration,read,angles
from issue import convert,digest
metrics=defaultdict(list)
fail=[]
def test(name,x,limit=1e-10,low=-1):
    v=float(np.max(abs(x)))
    metrics[name].append(v)
    if not low<v<limit:fail.append([case,k,l,name,v])
saved={}
rows=[]
for rec in json.load(open('locked.json')):
    case=rec['case']
    k,l=rec['bits']
    i,law=case
    if k==l==0:
        d=calibration(case)
        total=predicted=0j
    assert digest(d)==rec['hash']
    prob,ports=read(case,k,l)
    F=2*np.mean(angles.conj()*(ports[:,1]-ports[:,0]))
    naive,plain,inverse=[complex(*rec[name]) for name in ['naive','plain','inverse']]
    test('weight',prob-(.375 if k==l else .125))
    test('inverse',F-inverse)
    total+=(2*k-1)*(2*l-1)*prob*F
    predicted+=(2*k-1)*(2*l-1)*prob*inverse
    if k==l==1:test('average',total-predicted)
    for e in product([-1e-4,1e-4],repeat=4):
        perturbed=inverse+rec['scale']*2*np.mean(angles.conj()*e)/.1
        test('perturbed',F-perturbed,.001)
    if law!='handling':test('noHandling',F-plain)
    else:test('ordinaryMiss',F-plain,10)
    if law in ('plus','minus'):test('visibleMiss',F-naive,10,.01)
    if law=='plus':saved[i,k,l]=(F,d['visible'])
    if law=='minus':
        f,v=saved[i,k,l]
        test('collision',d['visible']-v)
        test('split',F-f,10,.02)
    rows.append(dict(case=case,bits=[k,l],prob=prob,F=F,ports=ports,order=d['ports']))
if sum(x>.01 for x in metrics['ordinaryMiss'])<24:fail.append('ordinaryMiss')
json.dump(rows,open('hidden-records.json','w'),default=convert,separators=(',',':'))
print(json.dumps(dict(fail=fail,metrics={k:[len(v),min(v),max(v),sum(x>.01 for x in v)] for k,v in metrics.items()}),indent=1))
