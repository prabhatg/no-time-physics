"""Allow all eight flag words and arbitrary adaptive classical process noise."""
from audit import *
from certify import certify
from scipy.sparse import csr_matrix
def processes():
    W=set()
    for i in range(3):
        pool=[]
        for j in range(3):
            if j==i:continue
            k=3-i-j
            for b,c,d in product(bits,repeat=3):
                pool.append([b*(4>>j)+(c,d)[u[j]]*(4>>k) for u in U])
        for a in bits:
            for s,t in product(pool,repeat=2):
                W.add(tuple((s,t)[u[i]][r]+a*(4>>i) for r,u in enumerate(U)))
    return sorted(W)
if __name__=='__main__':
    W=processes()
    H=np.eye(8,dtype=int)[np.array(W+[[U.index(flag(*u)) for u in U]])]
    for rank in [(0,1,2),(1,0,2)]:
        rows=[np.ones(len(H),int)]
        for n in range(1,4):
            for u in U:
                v=tuple(u[i] if i in rank[:n-1] else 0 for i in range(3))
                if u==v:continue
                for z in product(bits,repeat=n):
                    ids=[i for i,t in enumerate(U) if tuple(t[j] for j in rank[:n])==z]
                    rows.append((H[:,U.index(u),:]-H[:,U.index(v),:])[:,ids].sum(1))
        A=csr_matrix(rows)
        b=np.r_[1,np.zeros(len(rows)-1,int)]
        res=linprog(np.r_[np.zeros(len(W)),-1],A_eq=A,b_eq=b)
        print(rank,len(W),-res.fun)
        h,x=certify('bare'+str(rank[0]),A,b,res,F(1,3))
        for i,t in enumerate(x[:-1]):
            if t:print(''.join(map(str,W[i])),F(t,h))
