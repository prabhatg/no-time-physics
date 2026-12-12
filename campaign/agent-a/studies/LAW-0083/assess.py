import numpy as np,json
from cert_device import outcome,angles
from issue import convert
from collections import defaultdict
rows=[];fail=[];stats=defaultdict(list)
for r in json.load(open('certificates.json')):
    case=r['case']
    i,label,sig=case
    k,l=r['bits']
    y=outcome(case,k,l)
    F=2*np.mean(angles.conj()*(y[:,1]-y[:,0]))
    center=complex(*r['center'])
    radius=r['radius']
    err=abs(F-center)
    accepted=radius<=.01
    base=r['identity']<=.01
    stats[label].append((err,radius,accepted,base))
    if err>radius+1e-10 or (label in ('visible','weak') and not accepted) or (label=='strong' and (accepted or abs(err-radius)>1e-10)):
        fail.append([case,k,l,err,radius])
    if sig==-1:
        m=rows[-4]
        assert m['bits']==[k,l] and m['case']==[i,label,1]
        for key in ['inputs','h','C','center','radius']:
            assert np.max(abs(np.array(r[key])-np.array(m[key])))<1e-10
        if abs(F+m['F']-2*center)>=1e-10: fail.append([case,k,l,'offset',abs(F+m['F']-2*center)])
    rows.append(dict(**r,F=F,error=err,ports=y))
total=sum(stats.values(),[])
if sum(int(u)-int(v) for a,b,u,v in total)<40:fail.append('improvement')
stats['all']=total
def summary(q):
    x,y,u,v=map(np.array,zip(*q))
    return dict(n=len(q),certified=int(u.sum()),base=int(v.sum()),maxError=max(x),
        largestAccepted=max(x[u],default=None),minRadius=min(y),maxRadius=max(y),maxExcess=max(x-y))
print(json.dumps(dict(fail=fail,summary={k:summary(v) for k,v in stats.items()}),indent=1))
json.dump([dict(F=r['F'],error=r['error'],ports=r['ports']) for r in rows],open('cert-outcomes.json','w'),default=convert,separators=(',',':'))
