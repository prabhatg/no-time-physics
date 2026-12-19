"""Staggered gauge theory ED. States labelled by occupation mask and boundary winding."""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.special import k0
def sector(n,particles,first=0):
    bits=1<<np.arange(n)
    masks=np.arange(2**n)
    masks=masks[np.array([i.bit_count()==particles for i in range(2**n)])]
    occ=(masks[:,None]&bits!=0).astype(int)
    sign=(-1)**(np.arange(n)+first)
    sea=(1-sign)//2
    return bits,masks,np.cumsum(occ-sea,axis=1),(occ-sea)@sign
def graph(n,q,cut,first=0,charge=0):
    bits,masks,L,mass=sector(n,n//2+charge,first)
    if cut:
        choose=np.arange(-cut-n//2-1,cut+n//2+2)
        j,k=np.where(abs(L.sum(1)[:,None]+n*(choose[None,:]+q))<=cut*n)
        w=choose[k];L=L[j]+w[:,None];masks=masks[j];mass=mass[j]
        assert (L[:,-1]==w).all()
    else:
        w=np.zeros_like(masks);L=L[:,:-1]
    code=masks+w*2**n
    a=np.argsort(code);tab=code[a]
    r=[];s=[]
    for i in range(n if cut else n-1):
        l=(i+1)%n
        # hop i to l, L_i decreases by one, number unchanged
        u=np.flatnonzero((masks&bits[i]!=0)&(masks&bits[l]==0))
        dest=(masks[u]^bits[i]^bits[l])+(w[u]-int(l==0))*2**n
        h=np.searchsorted(tab,dest).clip(max=len(tab)-1)
        ok=(tab[h]==dest)
        v=a[h[ok]];u=u[ok]
        assert (L[u,i]-L[v,i]==1).all()
        assert (np.abs(L[u]-L[v]).sum(1)==1).all()
        r.append(u);s.append(v)
    r=np.concatenate(r);s=np.concatenate(s)
    T=coo_matrix((np.ones(len(r)),(r,s)),shape=(len(code),len(code))).tocsr()
    return T+T.T,L,mass
