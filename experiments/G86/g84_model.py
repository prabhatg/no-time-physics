"""Static material Hamiltonian on the ready sector of a three-slot bank."""
import csv
import itertools
from functools import lru_cache
import numpy as np
from scipy.sparse import block_diag,diags
from scipy.sparse.linalg import splu
from scipy.linalg import solve

CAP=3
WORDS=[''.join(x) for l in range(CAP+1) for x in itertools.product('RF',repeat=l)]
STATES=[(w,len(w)) for w in WORDS]+[(w,len(w)-1) for w in WORDS if w]
INDEX={s:i for i,s in enumerate(STATES)}
SIZE=len(STATES)
DIM=2*SIZE
N=40
G=2.5192588120856167
GAP=.24
CHANNEL=np.tile([0.,GAP],SIZE)
U=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
def profile(start,width):
    a=np.zeros(N);s=np.hanning(width+2)[1:-1];a[start:start+width]=s/s.sum()
    return a
def opr(pairs):
    m=np.zeros((SIZE,SIZE))
    for a,b in pairs:
        i,j=INDEX[a],INDEX[b];m[i,j]=m[j,i]=1
    return m
eligible=[w for w in WORDS if len(w)<CAP]
A=opr([((w,len(w)),(w+'R',len(w))) for w in eligible])
B=opr([((w+'R',len(w)),(w+'F',len(w))) for w in eligible])
P=opr([((w,len(w)-1),(w,len(w))) for w in WORDS if w])
@lru_cache(None)
def potentials(mode):
    assert mode in ('active','locked','dark')
    h=np.tile(np.diag(CHANNEL),(N,1,1))
    for shift in (0,1):
        proj=np.outer(U[shift],U[shift])
        h[19+shift]+=.35*np.kron(np.eye(SIZE),proj)
        if mode!='dark':
            h+=G*profile(10+shift,8)[:,None,None]*np.kron(A,proj)
            h+=G*profile(21+shift,8)[:,None,None]*np.kron(B,proj)
        if mode=='active':
            pad=profile(1+shift,5)+profile(33+shift,5)
            h+=np.pi*pad[:,None,None]*np.kron(P,proj)
    return h
def leads(k):
    e=-2*np.cos(k);q=np.arccos((CHANNEL-e)/2)
    assert np.isfinite(q).all()
    return e,q,2*np.sin(q)
@lru_cache(None)
def minus_h(mode):
    a=block_diag([-b for b in potentials(mode)],format='csc')
    b=np.ones((N-1)*DIM)
    return a+diags([b,b],[-DIM,DIM],shape=a.shape,format='csc')
def scatter(k,mode):
    e,q,v=leads(k);end=np.r_[0:DIM,(N-1)*DIM:N*DIM]
    shift=np.full(N*DIM,e,dtype=complex);shift[end]+=np.tile(np.exp(1j*q),2)
    sys=minus_h(mode)+diags(shift,format='csc');rhs=np.zeros((N*DIM,2*DIM),complex)
    rhs[end,np.arange(2*DIM)]=1
    ret=splu(sys).solve(rhs)[end];w=np.tile(np.sqrt(v),2)
    return 1j*w[:,None]*ret*w[None,:]-np.eye(2*DIM)
def transfer(k,mode):
    e,q,v=leads(k);one=np.eye(DIM);zero=np.zeros_like(one);t=np.eye(2*DIM)
    for h in potentials(mode):t=np.block([[h-e*one,-one],[one,zero]])@t
    w=np.diag(1/np.sqrt(v));pos=np.diag(np.exp(1j*q));neg=pos.conj()
    li=np.vstack((w,neg@w));lo=np.vstack((w,pos@w))
    ri=np.vstack((neg@w,w));ro=np.vstack((pos@w,w))
    return solve(np.column_stack((t@lo,-ro)),np.column_stack((-t@li,ri)))
