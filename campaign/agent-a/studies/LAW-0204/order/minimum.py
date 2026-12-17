from sprinkle import draw
import numpy as np,csv
from collections import Counter
def gate(count,h,d):
    if count<=0:return -1
    return int(27**d*h<=250**d*count<=33**d*h)
D=10**7
print('d n r mode past future minimum h hit oracle')
stats=Counter()
for q in csv.DictReader(open('panel.csv')):
    d,n,r,t=map(int,(q['d'],q['n'],q['r'],q['t']))
    mode=q['mode']
    P,R,g=draw(d,n,r,mode)
    ids=np.flatnonzero(g==4)
    X=np.rint(P[ids]*D).astype('int64')
    dt=X[:,0]-D
    mask=(dt**2-np.sum(X[:,2:]**2,axis=1))>np.maximum((X[:,1]-7400000)**2,(X[:,1]-9800000)**2)
    past,future=np.flatnonzero(mask&(dt<0)),np.flatnonzero(mask&(dt>0))
    K=R[np.ix_(ids,ids)]
    assert np.all(K[np.ix_(past,future)])
    z=min((np.count_nonzero(K[i]&K[:,j]) for i in past for j in future),default=-1)
    h=len(ids)
    a=gate(z,h,t)
    b=gate(z,h,d)
    print(d,n,r,mode,len(past),len(future),z,h,a,b)
    label=(mode,d,'hold' if r else 'old')
    stats[label,'rows']+=1
    stats[label,'nopair']+=int(z<0)
    stats[label,'zero']+=int(z==0)
    stats[label,'hit']+=int(a==1)
    stats[label,'oracle']+=int(b==1)
print('summary mode d panel rows noPair zero hit oracle')
for x in sorted(set(row[0] for row in stats)):
    print(*x,*[stats[x,k] for k in ('rows','nopair','zero','hit','oracle')])
