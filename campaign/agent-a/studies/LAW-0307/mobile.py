"""Corner-resolved mobile slab with exact atomic and two-orbital cluster resolvents.
The embedding omits intercluster vertex corrections and spatial scattering.
"""
import numpy as np
from scipy.linalg import eigh,eig_banded
from math import sqrt
def log(*x):
    print(*(format(v if abs(v)>1e-10 else 0.,'.7g') if isinstance(v,(float,np.floating)) else v for v in x))
def op(s,ix):
    sign=1
    for j in ix:
        if (s&((1<<j)-1)).bit_count()%2:sign=-sign
        s^=1<<j
    return s,sign
def base():
    T=np.zeros((256,256));U=np.zeros_like(T)
    a=np.zeros((2,256,256))
    for x in range(256):
        for i in range(4):
            if (x>>(2*i))&3 in [1,2]:T[x,x^(3<<(2*i))]=-1
        for j in range(2):
            if (x>>j)&85 in [0,85]:
                y,v=op(x,range(j,8,2));U[y,x]=-v
            if x>>j&1:
                y,v=op(x,[j]);a[j,y,x]=v
    return T,U,a
T,U,a=base()
def dimer(g):
    H=T+g*U
    E,V=eigh(H)
    assert E[1]-E[0]>1.e-8
    W=[];p=[]
    # In each degenerate eigenspace combine all residues before embedding.
    for sign,A in [(1,a.transpose(0,2,1)),(-1,a)]:
        f=np.array([V.T@(b@V[:,0]) for b in A])
        for group in np.split(np.arange(256),np.where(np.diff(E)>1e-8)[0]+1):
            val,vec=eigh(f[:,group]@f[:,group].T)
            for j,v in enumerate(val):
                if v>1e-17:
                    W.append(vec[:,j]*sqrt(v));p.append(sign*(E[group[0]]-E[0]))
    P=np.array(p);B=np.array(W).T
    assert np.max(abs(B@B.T-np.eye(2)))<1e-10
    R=-(B/P)@B.T
    assert np.max(abs(R.diagonal()))<1.e-9
    d=sum((B[0]/P)**2)
    log('cluster g c d',g,R[0,1],d)
    for i,x in enumerate(p):log('pole',g,x,B[0,i]**2,B[0,i]*B[1,i],B[1,i]**2)
    return P,B,R[0,1],d
atom=lambda g:(np.array([-g,g]),np.ones((1,2))/sqrt(2))
def slab(t,g,m,cluster):
    blocks=[(np.zeros(1),np.ones((1,1)))]*(2*m-1)
    if cluster is None:blocks+=[atom(g)]*(2*m+1)
    else:blocks+=[cluster[:2]]*m+[atom(g)]
    edges=sum(len(p) for p,b in blocks)
    w=2*max(len(p) for p,b in blocks)
    H=np.zeros((w,edges))
    i=offset=0
    for p,b in blocks:
        l=len(p)
        H[0,i:i+l]=p
        if i:
            x=t if offset%2 else -1
            for k,row in enumerate(last[::-1]):
                H[k+1:k+1+l,i-k-1]=x*row*b[0]
        if offset==2*m-1:Bindex=i;Brow=b[0]
        last=b[-1];offset+=len(b);i+=l
    assert offset==4*m
    vals,v=eig_banded(H,lower=True,select='v',select_range=(-.10000001,.10000001))
    a=v[2*m-2]**2
    b=(Brow@v[Bindex:Bindex+len(Brow)])**2
    # Last weak A equation also contains B_(m-1), unlike the m=1 toy.
    C,d=cluster[2:] if cluster else (0,1/g**2)
    r=abs(t*C)
    denom=sum(t**(-2*j) for j in range(m))+t*t*(d*sum(r**(2*j) for j in range(m))+r**(2*m)/g**2)
    pred=1/denom
    zero=a[abs(vals)<1e-8].sum()
    assert abs(pred-zero)<1.e-6,(t,g,m,pred,zero)
    return [r,pred,*[x[abs(vals)<=z+1.e-9].sum() for z in (.05,.1) for x in (a,b)]]
if __name__=='__main__':
    print('data t g/t m model ratio predictedZero A05 B05 A10 B10')
    for t in [2,4,6]:
        records=[]
        for j in range(1,31):
            g=j*t
            D=dimer(g)
            for m in [4,16,64]:
                for model,c in [('atom',None),('dimer',D)]:
                    vals=slab(t,g,m,c)
                    log('data',t,j,m,model,*vals)
                    if m==64 and c:records.append(vals)
        x=np.array(records)
        log('summary',t,*x.min(axis=0),*x.max(axis=0))
