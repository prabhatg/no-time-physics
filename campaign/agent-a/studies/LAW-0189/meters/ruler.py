import numpy as np
import subprocess,sys
from io import StringIO
from scipy.sparse.csgraph import connected_components,shortest_path
L=6;n=L**3
def lengths(prev):
    # Recover directed lines by the unique two-step path property.
    assert np.array_equal(np.sort(prev.ravel()),np.arange(3*n))
    A=np.zeros((n,n),int)
    A[prev//3,np.arange(n)[:,None]]=1
    assert A.sum()==3*n and not np.any(A&A.T)
    B=A@A
    edges=np.argwhere(A);E=np.full(A.shape,-1)
    E[tuple(edges.T)]=np.arange(3*n)
    parent=np.arange(3*n)
    def find(i):
        while i!=parent[i]:i=parent[i]
        return i
    def merge(x,y): parent[find(x)]=find(y)
    for k,(a,b) in enumerate(edges):
        for c in np.where(A[b])[0]:
            if B[a,c]==1:merge(k,E[b,c])
            elif B[a,c]==2:
                d,=set(np.where(A[a]&A[:,c])[0])-{b}
                merge(k,E[d,c])
            else:raise ValueError()
    labels=np.array([find(i) for i in range(3*n)])
    assert len(np.unique(labels))==3
    d2=np.zeros(A.shape)
    for h in np.unique(labels):
        m=A.copy()
        i,j=edges[labels==h].T
        m[i,j]=0
        p,t=connected_components(m,directed=False)
        H=np.zeros((p,p));H[t[i],t[j]]=1
        assert np.all(H.sum(0)==1) and np.all(H.sum(1)==1)
        d2+=shortest_path(H,directed=False)[t[:,None],t]**2
    return A,d2

rng=np.random.default_rng(189)
records=np.loadtxt(sys.argv[1]).reshape(2,4,n,3)
cases=[];f=StringIO()
points=np.indices((L,L,L)).reshape(3,-1)[::-1].T
for h in range(2):
    lab=rng.permutation(n)
    truth=points[lab]
    b=records[h][:,lab,:]
    b=np.take_along_axis(b,rng.random((n,3)).argsort(axis=1)[None],axis=2)
    assert np.max(abs(b))<=np.pi
    for key,reps,eps in [('clear',1,0.),('bounded',4,1e-4),('null',4,1e-4)]:
        y=b[:reps].reshape(reps,3*n).copy()
        if key=='null':y=y[:,rng.permutation(3*n)]
        y+=eps*rng.uniform(-1,1,y.shape)
        cases.append((h,key,reps,truth))
        print(reps,eps,file=f)
        np.savetxt(f,y)
stream=subprocess.check_output([sys.argv[2]],input=f.getvalue(),text=True)
rows=np.loadtxt(StringIO(stream),dtype=int).reshape(-1,n,4)
p=0
for h,key,reps,truth in cases:
    for r in range(reps):
        row=rows[p];p+=1
        if r==2:continue
        c=row[:,0]
        print('start',h,key,r+1,'zero unique multi',sum(c==0),sum(c==1),sum(c>1),end=' ')
        if np.any(c!=1):
            print('abstain');continue
        A,d2=lengths(row[:,1:])
        v=(truth[None]-truth[:,None])%L
        D=np.minimum(v,L-v)
        print('adjacency errors',np.sum(A!=(v.sum(2)==1)),'squared errors',np.sum(d2!=(D*D).sum(2)),'of',n*n)
