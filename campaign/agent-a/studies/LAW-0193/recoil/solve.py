"""Floating search only. Positive test vectors for check.py."""
import json,sys,gzip
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.optimize import brentq
scale=10**10
def emit(L,d,W):
    j=np.arange(L)
    p=W*((j+L//2)%L-L//2)/L
    a=2*np.pi/W
    w=np.floor(np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(a*p))-2)/a*scale)/scale
    w[0]=1
    h=1/d
    delta=h*h*np.mean(1/(2*w-1))
    data={'L':L,'d':d,'W':W,'w':np.rint(w*scale).astype('int64').tolist(),'single':[],'pair':[]}
    def ints(x):return np.rint(x/x.max()*10**15).astype('int64').tolist()
    for k in j:
        t=w+w[k-j]
        val=brentq(lambda z:w[k]+delta-z-h*h*np.mean(1/(t-z)),0,t.min()-1e-10,xtol=1e-14)
        data['single'].append(ints(np.r_[1,h/(t-val)]))
    errors=[]
    for P in (0,1,2):
        k=P*L//W
        y=np.repeat(j,L);a=np.tile(j,L)
        b=(k-y-a)%L
        D=np.r_[np.tile(w+w[k-j]+delta,2),w[a]+w[b]+w[y]]
        rows=[];cols=[];vals=[]
        for start in range(0,len(D),L):
            rows.extend(start+y);cols.extend(start+a);vals.extend(np.full(L*L,-2*h*h/L))
        for target in ((k-b)%L,L+(k-a)%L):
            ph=2*L+np.arange(L*L)
            rows.extend(target);cols.extend(ph);vals.extend(np.full(L*L,-h/L**.5))
            rows.extend(ph);cols.extend(target);vals.extend(np.full(L*L,-h/L**.5))
        A=coo_matrix((vals,(rows,cols)),shape=(len(D),)*2).tocsr()+diags(D)
        lam,V=eigsh(A,k=2,which='SA',tol=1e-13,v0=np.random.default_rng(192).normal(size=len(D)))
        r=eigsh(A,k=1,which='SA',tol=1e-13,v0=np.ones(len(D)),return_eigenvectors=False)[0]
        assert abs(r-lam[0])<1e-10
        E=lam[0]
        x=np.abs(V[:,0]);x[2*L:]*=L**.5
        data['pair'].append(ints(x))
        if P==0:data['u']=round(10**12/np.mean(1/(2*w-E)))
        errors.append([P,round(E,8),round(lam[1],8)])
    print(W,L,d,'two starts agree',errors,flush=True)
    return data
with gzip.GzipFile(sys.argv[1],'wb',mtime=0) as out:
    out.write(json.dumps([emit(n,d,W) for W in (8,16) for n in (16,32,48,64) for d in (2,4)],separators=(',',':')).encode())
