import json, numpy as np
from ladder import world
from corrected import step
pred=np.array(json.load(open('fresh.json'))).reshape(4,3,12,5)
old=json.load(open('battery-data.json'))
runs=[]
for n in (2,4,6):
    for s in (1,-1):
        repaired=step(n,s,'short')
        assert np.max(abs(repaired-old[(n-2)+(s<0)][3][0]))<1e-8
for n in (5,8):
    for s in (1,-1):
        results=[]
        for cap,tag,reverse,twirl in [(3,0,False,0),(2,0,False,0),(3,0,True,0),(3,0,False,1),(3,0,True,1),
                                      (3,0,False,2),(3,0,True,2),(3,1,False,0)]:
            y,e=world(n,s,cap,tag,reverse,twirl,idle=.237)
            results.append([y.round(11).tolist(),round(e,11)])
        runs.append(results)
        a=np.array([v for v,_ in results])
        err=np.max(abs(a[:3]-pred[len(runs)-1]))
        one,two,many=[np.max(abs(a[i,:,0]-a[j,:,0])) for i,j in [(0,2),(3,4),(5,6)]]
        print(n,s,'error',err,'max refusal',a[1,:,4].max(),'max parity deltas',one,two,many,'logged echo',results[-1][-1])
        assert err<1e-8 and many<1e-8
        assert np.max(abs(a[0,0]-a[2,0]))<1e-8
        assert abs(a[0,0,0]-a[1,0,0])<1e-8
open('fresh-data.json','w').write(json.dumps(runs,separators=(',',':')))
