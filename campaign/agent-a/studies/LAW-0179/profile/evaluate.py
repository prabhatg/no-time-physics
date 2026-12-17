"""Synthetic-order benchmark. All family labels and geometry stay at the evaluator."""
from pathlib import Path
import numpy as np
import scipy.sparse as sp
import scipy.sparse.csgraph as cs
import json,sys,tempfile,shutil,subprocess,math
def cloud(n,rng):
    points=[]
    while sum(len(g) for g in points)<n:
        t=rng.uniform(-1,1,(n,1))
        x=rng.normal(size=(n,3))
        x*=rng.random((n,1))**(1/3)/np.linalg.norm(x,axis=1)[:,None]
        points.append(np.hstack([t,x])[(abs(t[:,0])+np.linalg.norm(x,axis=1))<1])
    pts=np.vstack(points)[:n]
    from scipy.spatial.distance import cdist
    r=cdist(pts[:,1:],pts[:,1:])
    dt=pts[None,:,0]-pts[:,None,0]
    return dt>r

def blocks(n,p,kind,rng):
    x=(1/(705600*p**3))**.25
    y=((1/2100-2*x**3*(p*p+p))/p**2)**(1/3)
    z=((1/20-3*x*x*(p+1)-y*y*(2*p+1))/p)**.5
    assert min(x,y,z)>0 and 4*x+3*y+2*z<1
    A=np.zeros((n,n),bool)
    parts=[[round(f*n)]*k for f,k in [(x,4),(y,3),(z,2)]]
    if kind=='three':
        u,v,w=sorted(np.roots([1,-1,.25,-1/84]))
        parts=[]
        for m in [n//5+(i<n%5) for i in range(5)]:
            a,b=[round(float(t*m)) for t in (u,v)]
            parts.append([a,b,m-a-b])
    if kind=='enriched':parts+=[[1,k,1] for k in range(1,10)]
    if kind=='biased': weights=rng.random(n)
    off=0
    for part in parts:
        end=off+sum(part)
        assert end<=n
        for a,b in zip(part,part[1:]+[0]):
            i=slice(off,off+a)
            j=slice(off+a,off+a+b)
            if p<1:
                prob=p if kind=='thinned' else .6+.2*(weights[i,None]+weights[None,j])
                A[i,j]=rng.random((a,b))<prob
            else:
                A[i,j]=True
            A[i,off+a+b:end]=True
            off+=a
    if kind in ['enriched','thinned','biased']:
        assert off<n
        A[-1,:-1]=True
    return A

def score(A):
    n=len(A)
    X=sp.csr_matrix(A,dtype=np.int64)
    paths=X@X
    paths.eliminate_zeros()
    assert paths.multiply(X).sum()==paths.sum() and not np.any(np.diag(A))
    h=np.bincount(paths.data,minlength=1)
    h[0]=X.nnz-paths.nnz
    hist={int(i):int(h[i]) for i in h.nonzero()[0]}
    f=X@np.ones(n,dtype=np.int64)
    g=X.T@np.ones(n,dtype=np.int64)
    chains=[X.nnz,int(g@f),int(g@(X@f))]
    assert h.sum()==chains[0] and np.arange(len(h))@h==chains[1] and paths.sum(axis=0).A1@f==chains[2]
    return [n,chains,hist],cs.connected_components(X,directed=False,return_labels=False)

def trial(cases):
    seq=np.random.default_rng(179395).permutation(len(cases))
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy('legacy.py',tmp)
        shutil.copy('cuts.py',tmp)
        text=''.join(json.dumps(['geometry',cases[i][2]])+'\n' for i in seq)
        lines=subprocess.check_output([sys.executable,'-IB','legacy.py'],input=text,cwd=tmp,text=True)
        data=''.join(json.dumps([cases[i][2],json.loads(s)])+'\n' for i,s in zip(seq,lines.splitlines()))
        result=subprocess.check_output([sys.executable,'-IB','cuts.py'],input=data,cwd=tmp,text=True)
    rows=[json.loads(s) for s in result.splitlines()]
    assert len(rows)==len(cases)
    return [rows[j] for j in np.argsort(seq)]

def main():
    cases=[]
    rng=[np.random.default_rng(179392+i) for i in range(3)]
    for n in [768,1280,1792]:
        for k,num,source in [('flat',16,0),('three',1,0),('four',1,0),('enriched',1,0),('thinned',8,1),('biased',8,2)]:
            for j in range(num):
                a=cloud(n,rng[source]) if not source and k=='flat' else blocks(n,.8 if source else 1,k,rng[source])
                record,ncomp=score(a)
                if k in ('enriched','thinned','biased'):assert ncomp==1
                cases.append((k,j,record,ncomp))
    outcomes=trial(cases)
    print('N family cases connected prior four support peak broad  peak-min peak-max bins-min mean bins-max')
    D={}
    with open(sys.argv[1],'w') as out:
        for case,row in zip(cases,outcomes):
            k,j,(n,c,h),ncomp=case
            print(json.dumps([case,row],separators=(',',':')),file=out)
            gates,peak,count=row
            D.setdefault((n,k),[]).append([int(ncomp==1),*gates,peak,count])
    for (n,k),r in D.items():
        X=np.array(r)
        print(n,k,len(r),*X[:,:6].sum(0).astype(int),'%.4f %.4f %d %.2f %d'%(X[:,6].min(),X[:,6].max(),X[:,7].min(),X[:,7].mean(),X[:,7].max()))
if __name__=='__main__':main()
