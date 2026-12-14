import json,numpy as np,hashlib
from collections import defaultdict
from sharp import runs
s=np.array([-1,1])
roots=np.array([1,-1j,-1,1j])
def fringe(v):
    return np.dot(roots,v.sum((1,2))@s)/2
metrics=defaultdict(list)
groups=defaultdict(lambda:np.zeros(4,complex))
rows=[]
fail=[]
def check(k,v):
    e=float(np.max(abs(v)))
    metrics[k].append(e)
    if e>1e-10:fail.append([case,k,e])
for case,p,one,two,again,rev in runs():
    n,m,r,k,l,mode=case
    a,b=s[k],s[l]
    norm=2+(a+b)**2
    u=fringe(one)
    v=fringe(two)
    h=np.einsum('i,j,k,l,ijkl',roots,roots,s,s,again)/4
    check('weight',p-norm/16)
    check('F1',u-((a+b)*(1+a*b)/norm if mode=='reuse' else 0))
    check('F2',v-(a*b/norm if mode in ('reuse','parity') else 0))
    check('pair',v-h)
    check('opp',v+fringe(rev))
    for q in (one,two,rev):check('prob',q.sum((1,2,3))-1)
    check('prob',again.sum((2,3))-1)
    if mode=='parity':par=one;pv=v
    if mode=='copy':
        check('collision',one-par)
        metrics['gap'].append(abs(v-pv))
        if abs(v-pv)<.16:fail.append(case)
    groups[n,m,r,mode]+=p*np.array([1,u,v,a*b*v])
    rows.append(dict(case=case,p=p,F1=u,F2=v,H=h,rev=fringe(rev),
                 hashes=[hashlib.sha256(q.tobytes()).hexdigest() for q in (one,two,again,rev)]))
for key,v in groups.items():
    check('total',v-np.array([1,0,0,.25 if key[-1] in ['reuse','parity'] else 0]))
json.dump(rows,open('sharp-records.json','w'),default=lambda x:[x.real,x.imag],indent=1)
print(json.dumps(dict(fail=fail,metrics={k:[len(v),min(v),max(v)] for k,v in metrics.items()}),indent=1))
