"""Supplementary nullity bounds after the SJ response test."""
from clock import host,np
from flint import nmod_mat

def nullity(j,p=65537):
    U=host(j)
    y=U[U[:,0].argsort(),1]
    n=len(y)
    L=np.tril((y[:,None]>y[None,:]).astype(float),k=-1)
    H=(L@L).astype(int)
    B=(L-L.T).astype(np.int8)
    twins=n-len(set(map(bytes,B)))
    lower=twins+twins%2
    f=np.array([8*pow(9,-1,p)*pow(2,-k,p)*(1-2*k+k*(k-1)//2)%p for k in range(n)])
    C=L.astype(int)*f[H]
    A=nmod_mat(((C-C.T)%p).tolist(),p)
    upper=n-A.rank()
    assert lower<=upper
    print('host',j,'twin differences',twins,'exact nullity bounds',lower,upper,flush=True)

if __name__=='__main__':
    for j in range(4):nullity(j)
