import numpy as np
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh,LinearOperator
from common import sample
import ctypes as c
import sys
lib=c.CDLL(sys.argv[1])
cost=lib.cost
cost.restype=c.c_double
ptr=lambda t:np.ctypeslib.ndpointer(dtype=t,flags='C_CONTIGUOUS')
cost.argtypes=[c.c_int,ptr(np.int8),ptr(float),ptr(float),c.c_double]

def initial(R):
    n=len(R)
    x=np.sqrt((R.sum(0)+.5)/n)
    y=np.sqrt((R.sum(1)+.5)/n)
    t=(x-y)/2
    r=np.sqrt(np.maximum(.25+t*t-(x+y)/2,.001))
    # Remove radially symmetric modes from comparability adjacency.
    idx=np.minimum(9,((t+.5)*10).astype(int))*4+np.minimum(3,(r*8).astype(int))
    cnt=np.maximum(1,np.bincount(idx))
    def center(x):return x-(np.bincount(idx,x)/cnt)[idx]
    A=(R|R.T).astype(float)
    def product(x):return center(A@center(x))
    v0=np.random.default_rng(187).normal(size=n)
    D,V=eigsh(LinearOperator((n,n),matvec=product,dtype=float),k=3,which='LA',v0=v0,tol=1e-10)
    V[np.linalg.norm(V,axis=1)<1e-11]=np.random.default_rng(187).normal(size=V.shape)[np.linalg.norm(V,axis=1)<1e-11]
    V/=np.linalg.norm(V,axis=1)[:,None]
    return np.column_stack((t,r[:,None]*V))
def fit(R):
    n=len(R)
    P=initial(R)
    sign=np.ascontiguousarray(R.astype(np.int8)-R.T)
    def obj(x):
        g=np.zeros_like(x)
        f=cost(n,sign,x,g,gap)
        return f+reg*np.sum((x-u)**2),g+2*reg*(x-u)
    u=P.ravel().copy();x=u.copy()
    yield P
    for gap,reg,steps in [(.01,.1,30),(.002,.01,50),(.0005,.0003,70)]:
        opt=minimize(obj,x,jac=True,method='L-BFGS-B',options={'maxiter':steps,'gtol':1e-10,'ftol':1e-13})
        assert opt.status in (0,1)
        x=opt.x
        yield x.reshape(n,4)
def test(rep):
    X,R=sample(4,2048,rep)
    rng=np.random.default_rng([4,2048,rep,185603]);n=len(R)
    lab=rng.permutation(n)
    # Scramble original ordering and operate on new labels.
    X=X[lab]/2;R=R[np.ix_(lab,lab)]
    selected=[]
    while len(selected)<64:
        i,j=rng.choice(n,2,replace=False)
        if R[i,j] or R[j,i]:continue
        veto=np.any((R[:,i]&~R[:,j])|(R[j]&~R[i])) and np.any((R[:,j]&~R[:,i])|(R[i]&~R[j]))
        selected.append((i,j,veto))
    i,j,v=np.array(selected).T
    def lengths(x):
        d=x[i]-x[j];return np.sqrt(np.maximum(0,np.sum(d[:,1:]**2,axis=1)-d[:,0]**2))
    truth=lengths(X)
    return np.column_stack((i,j,v,truth,*[lengths(y) for y in fit(R)]))
def score(A):
    keep=A[:,2]>0
    print('marks',len(A),sum(keep),'ret',sum(keep)/len(A))
    for i in range(4,A.shape[1]):
        err=A[:,i]-A[:,3]
        rel=err/A[:,3]
        print('fit',i-4,*['%.8g'%q for q in [np.median(abs(rel[keep])),np.sqrt(np.mean(rel[keep]**2)),np.sqrt(np.mean(err[keep]**2)),np.max(abs(rel[keep])),np.sqrt(np.mean(rel**2)),np.min(A[:,i])]])
if __name__=='__main__':
    B=[]
    for rep in range(*map(int,sys.argv[2:4])):
        A=test(rep)
        print('rep',rep,flush=True)
        score(A)
        B.append(A)
    B=np.vstack(B)
    print('all')
    score(B)
    np.savetxt(sys.argv[4],B,fmt='%.9g')
