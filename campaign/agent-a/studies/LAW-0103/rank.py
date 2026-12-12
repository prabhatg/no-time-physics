"""Exact lower bound on rational rank by sparse elimination in a prime field."""
from model import make
from itertools import combinations,product
from collections import defaultdict
import numpy as np, hashlib

def basis(n):
    for size in [1,2]:
        for sites in combinations(range(n),size):
            for ops in product([1,2,3],repeat=size):
                yield sum(op<<(2*i) for i,op in zip(sites,ops))

def energy(n,variant):
    x,z,e=make(n)
    if variant=='sever':e=[row for row in e if row[:2]!=(8,0)]
    H={1<<(2*i):t for i,t in enumerate(x)}
    H.update({3<<(2*i):t for i,t in enumerate(z)})
    H.update({(3<<(2*i))|(3<<(2*j)):w for i,j,w in e})
    if variant=='symmetric':
        H={3<<(2*i):50 for i in range(n)}
        for i,j,w in e:
            for a in (1,2):H[(a<<(2*i))|(a<<(2*j))]=w
    return H

def bracket(a,b):
    # Hermitian Pauli strings I X Y Z, output [A,B]/(2i).
    k=0
    while a and b:
        i,j=a%4,b%4
        if i*j and i!=j:k+=1 if (j-i)%3==1 else -1
        a>>=2;b>>=2
    return (0,1,0,-1)[k%4]

def matrix(n,H):
    basis_list=list(basis(n))
    rows=defaultdict(dict)
    for j,b in enumerate(basis_list):
        for a,v in H.items():
            c=bracket(a,b)
            if c:rows[a^b][j]=c*v
    assert all(sum(x*H.get(basis_list[i],0) for i,x in row.items())==0 for row in rows.values())
    return basis_list,rows

def rank(rows,p):
    piv={}
    proof=[]
    for name,r in sorted(rows.items(),key=lambda x:(len(x[1]),x[0])):
        u={i:x%p for i,x in r.items() if x%p}
        while u:
            j=min(u)
            a=u.pop(j)
            if j not in piv:
                inv=pow(a,-1,p)
                piv[j]={i:y*inv%p for i,y in u.items()}
                proof.append((name,j,a))
                break
            for i,y in piv[j].items():
                v=(u.get(i,0)-a*y)%p
                if v:u[i]=v
                else:u.pop(i,None)
    return proof
def dense(n,H,B):
    ops=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    def decode(b):
        r=np.array([[1.]])
        for _ in range(n):r=np.kron(ops[b%4],r);b>>=2
        return r
    e=sum(v*decode(a) for a,v in H.items())
    M=np.stack([((e@y-y@e)/(2j)).ravel() for y in map(decode,B)])
    return np.linalg.matrix_rank(M)

if __name__=='__main__':
    for n,kind in [(4,'full'),(9,'full'),(20,'full'),(20,'sever'),(20,'symmetric')]:
        h=energy(n,kind)
        B,R=matrix(n,h)
        for p in [65537,1000003]:
            piv=rank(R,p)
            print(n,kind,'rows cols prime rank nullity',len(R),len(B),p,len(piv),len(B)-len(piv),flush=True)
            if n==4:assert dense(n,h,B)==len(piv)
            if (n,kind,p)==(20,'full',65537):
                np.savetxt('pivots.csv',piv,delimiter=',',fmt='%d',comments='',header='output_Pauli,pivot_column,pivot_mod_65537')
        if n==20 and kind=='full':
            ids=[B.index(k) for k in h]
            mat=np.array([[row.get(i,0) for i in ids] for row in R.values()])/1e4
            # perturb term coefficients by fractional weights
            Q=mat*np.array(list(h.values()))
            s=np.linalg.svd(Q,compute_uv=False)
            print('restricted columns, largest, smallest positive and null singular values',len(ids),s[0],s[-2],s[-1])
            v=.01*np.array([k in [1<<32,3<<32] for k in h])
            print('one percent B, normalized HS norm [H,G]/2i',np.linalg.norm(Q@v))
