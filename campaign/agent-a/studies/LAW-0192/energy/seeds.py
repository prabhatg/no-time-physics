"""Reconstruct the reviewer samples from 418 and test exact first-order splitting."""
from common import relation,covers
from flint import fmpz_mat
import numpy as np
def points(n,rng):
    accepted=[]
    while len(accepted)<n:
        x=rng.uniform(-1,1,(4*n,4))
        ok=np.abs(x[:,0])+np.linalg.norm(x[:,1:],axis=1)<=1
        accepted.extend(x[ok])
    p=np.array(accepted[:n])
    rng.normal(size=n)  # reviewer pure-gauge test
    return p[p[:,0].argsort()]
for n in (256,512,1024):
    rng=np.random.default_rng(20261215)
    for sample in range(4 if n==1024 else 6):
        p=points(n,rng)
        C=covers(relation(p)).astype(int)
        A=fmpz_mat((C-C.T).tolist())
        V,k=A.nullspace()
        B=fmpz_mat([[int(V[i,j]) for i in range(n)] for j in range(k)])
        assert (B*A).is_zero() and B.rank()==k
        raw=B.tolist()
        d=max(float(v).as_integer_ratio()[1] for v in p.flat)
        X=[[int(t*d) for t in row] for row in p]
        S=[fmpz_mat([[v*X[i][j] for i,v in enumerate(row)] for row in raw]) for j in range(3)]
        ranks=[]
        for a,b in [(0,1),(1,2)]:
            R=S[a]*A*S[b].transpose()
            ranks.append((R+R.transpose()).rank())
        print(n,sample,k,*ranks,flush=True)
        if ranks[0] and ranks[1]:
            import sys,json
            from math import gcd
            for row in raw+[[u+v for u,v in zip(row,col)] for i,row in enumerate(raw) for col in raw[:i]]:
                g=gcd(*map(int,row))
                q=[int(x)//g for x in row]
                f=[fmpz_mat([[q[i]*X[i][j] for i in range(n)]]) for j in range(3)]
                if not (f[0]*A*f[1].transpose()).is_zero() and not (f[1]*A*f[2].transpose()).is_zero():
                    with open(sys.argv[1]+f'/{n}_{sample}.json','w') as out:
                        json.dump(q,out)
                    break
            else:raise AssertionError
