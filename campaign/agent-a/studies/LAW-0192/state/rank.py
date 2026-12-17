from shared import get,covers
from flint import nmod_mat
import numpy as np
from scipy.sparse import csr_matrix
for n in (128,256,512,1024):
    C=covers(get(4,n,0)[1]).astype('int64')
    M=csr_matrix(C-C.T)
    H=(M.T@M).toarray()%1000003
    interior={int(i) for i in np.where(C.any(0)&C.any(1))[0]}
    adj={i:set(map(int,np.where(C[i]+C[:,i])[0])) for i in range(n)}
    count=0
    keep=interior.copy()
    rounds=[]
    while True:
        batch=set()
        for i in sorted(keep):
            J=[i]+sorted(adj[i])
            if nmod_mat(H[np.ix_(J,J)].tolist(),1000003).rank()==len(J):
                batch.add(i)
        if not batch:break
        rounds.append(len(batch))
        for i in batch:
            for j in adj[i]:adj[j].remove(i)
            count+=len(adj[i])
            adj[i].clear()
        keep-=batch
    print(n,len(interior),len(keep),count,sum(len(adj[i]) for i in keep),sum(len(adj[i]&keep) for i in keep)//2,*rounds,flush=True)
