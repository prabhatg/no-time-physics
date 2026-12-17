import numpy as np,csv
from scipy.sparse import csr_matrix
from scipy.special import j1
from field import smeared,get,intervals,pairs
from collections import defaultdict
def side(n,r):
    X,R=get(4,n,r)
    h=intervals(R);L=csr_matrix((R&(h==0)).astype(np.int32))
    # Every interior member is connected by two covers precisely for an antichain interior.
    anti=(L@L).toarray()==h
    i,j,s,eta=pairs(X,R)
    m=anti[i,j]
    y=2*j1(np.sqrt(s))/np.sqrt(s)
    z=h[i,j]
    for u,e in enumerate((n**(-1/3),.25,.0625,.015625)):
        w=smeared(4,e,n)
        for b,band in enumerate((eta<.5,eta>1)):
            for matched in (0,1):
                mask=band if not matched else band&(s>.04)&(s<.16)
                if not mask.any():continue
                hit=mask&m
                f=z[hit]
                A=np.stack([w[f]/e,f],axis=-1)
                target=np.stack([np.ones_like(f),y[hit]],axis=-1)
                coef=np.linalg.lstsq(A,target,rcond=1e-11)[0]
                residual=target-A@coef
                assert abs(A.T@residual).max(initial=0)<1e-5
                mse=(residual**2).sum(axis=0)/mask.sum()
                yield [n,r,u,b,matched,mask.sum(),hit.sum(),*(sum(f==j) for j in range(3)),*mse]
table=defaultdict(list)
with open('motif.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('N r design band matched count used n0 n1 n2 derivMSE freeMSE'.split())
    for n in (128,256,512,2048):
        for r in range(12 if n<2048 else 4):
            for row in side(n,r):
                w.writerow(['%.10g'%x for x in row])
                table[n,*row[2:5]].append(row[5:])
print('N design band matched antichainFraction derivativeFloor freeFloor')
for key,z in sorted(table.items()):
    q=np.array(z)
    floor=np.sqrt(np.average(q[:,-2:],axis=0,weights=q[:,0]))
    print(*key,'%.7g %.7g %.7g'%(q[:,1].sum()/q[:,0].sum(),*floor))
