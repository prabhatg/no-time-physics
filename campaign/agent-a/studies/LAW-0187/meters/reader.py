"""Calibrated evaluator and a neutral correlation-only decoder."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from collections import defaultdict

def recover(W):
    np.fill_diagonal(W,np.inf)
    ids=np.argsort(W,axis=1)
    n=len(W);k=np.arange(n)
    gap=min(W[k,ids[:,8]]-W[k,ids[:,7]])
    assert all(i in ids[j,:8] for i in range(n) for j in ids[i,:8]) and gap>1e-10
    adj=[set(r[:8]) for r in ids]
    edges=[(i,j) for i in range(n) for j in adj[i] if i<j]
    assert len(edges)==4*n
    I={e:k for k,e in enumerate(edges)}
    root=np.arange(len(edges))
    def find(a):
        while root[a]!=a:
            root[a]=root[root[a]]
            a=root[a]
        return a
    def merge(i,j,u,v):
        a=find(I[min(i,j),max(i,j)]);b=find(I[min(u,v),max(u,v)])
        root[a]=b
    for i,j in edges:
        for u in adj[i]-{j}:
            opposite=(adj[j]&adj[u])-{i}
            if not opposite:merge(i,j,i,u)
            else:
                v,=opposite
                merge(i,j,u,v)
    groups=defaultdict(list)
    for t,e in enumerate(edges):groups[find(t)].append(e)
    assert len(groups)==4
    xx=np.zeros((n,n),int)
    # Removing one color decomposes into parallel layers. Quotient into a cycle.
    for parallel in groups.values():
        mat=np.zeros((n,n),int)
        a,b=np.array(list(set(edges)-set(parallel))).T
        mat[a,b]=1
        m,S=connected_components(csr_matrix(mat),directed=False)
        dist=np.full((m,m),m)
        np.fill_diagonal(dist,0)
        a,b=np.array(parallel).T
        dist[S[a],S[b]]=dist[S[b],S[a]]=1
        for i in range(m):dist=np.minimum(dist,dist[:,i,None]+dist[i,:])
        xx+=dist[S[:,None],S[None,:]]**2
    return set(edges),xx,gap
import sys
from scipy.optimize import linprog
L=5
N=L**4
s=np.arange(N)
X=np.indices((L,)*4).reshape(4,-1).T
A=(X[:,None]-X[None])%L
B=np.minimum(A,L-A)
D=(B**2).sum(-1)
lab=np.random.default_rng(187).permutation(N)
DD=D[np.ix_(lab,lab)]
def test(n,c):
    Z=c[np.ix_(lab,lab)]
    Z=Z/np.sqrt(Z.diagonal()[:,None]*Z.diagonal())
    for kind in ('direct','inverse'):
        if kind=='inverse':
            if Z.min()<=0 or np.linalg.eigvalsh(np.sqrt(Z)).min()<=0:
                print(n,kind,'veto');continue
            W=np.linalg.inv(np.sqrt(Z))
        else: W=-Z.copy()
        np.fill_diagonal(W,np.inf)
        ids=np.argsort(W,axis=1)[:,:8]
        hits=np.sum(DD[s[:,None],ids]==1)
        print(n,kind,'directed correct',hits,end=' ')
        try:edges,d,gap=recover(W)
        except (AssertionError,ValueError,KeyError):
            print('reject');continue
        print('edges',len(edges),'squared correct',np.sum(DD==d),'gap %.6g'%gap)
def size(C):
    for a in range(4):
        mask=A[:,:,a]==0
        d=np.sqrt(D[mask]);c=C[mask]
        u,v=[c[d==i].mean() for i in (1,2)]
        e=1+np.log(u/c)/np.log(u/v)
        h=((A!=0).sum(2)>1)[mask]
        rms=lambda x: np.sqrt(np.mean(x**2))
        radius=lambda x: np.sqrt(np.average(x*x,weights=c))
        print('size',a,'r_graph r_atten RMS_abs RMS_rel profile(1,2)',*['%.7g'%z for z in [radius(d),radius(np.where(d==0,0,e)),rms((e-d)[h]),rms(((e-d)[h]/d[h])),u,v]])
def clock(g,c,w):
    p=np.exp(-1/g)
    out={}
    def est(l,r=None):
        if r is None:r=np.ones(len(g))
        a=w*l;b=w*r
        val=a.sum()/b.sum()
        return val,(a-val*b)/b.sum()
    def contrast(x,y):return x[0]-y[0],x[1]-y[1]
    def disp(x):
        val,z=x
        se=max(np.linalg.norm(z.reshape(-1,b).sum(1))/np.sqrt(1-b/len(g)) for b in (4,8,16))
        return '%.7g(%.4g)'%(val,se)
    for name,powr in [('single',1),('pairtag',2)]:
        event=p**powr
        base=est((g**powr).mean(1))
        print(name,'tag rate',disp(est(event.mean(1))))
        for k in [1,2]:
            for a in range(4):
                vals=[]
                for j in (k,-k):
                    idx=np.roll(s.reshape((L,)*4),-j,a).ravel()
                    y=(g[:,idx]+c[:,s,idx]/g**2)**powr
                    vals.append(contrast(est((event*y).mean(1),event.mean(1)),base))
                print(name,k,a,*map(disp,[*vals,contrast(*vals)]))
    for name in ('mixed','density'):
        con=[]
        for a in range(4):
            t=[]
            for k in range(3):
                idx=np.roll(s.reshape((L,)*4),-k,a).ravel()
                y=c[:,s,idx].copy()
                if name=='density': y+=g*g[:,idx]
                t.append(est(y.mean(1)))
            con.append(contrast(t[1],t[2]))
            print(name,a,*map(disp,t),'delta',disp(con[-1]))
        print(name,'axis minus 0',*[disp(contrast(v,con[0])) for v in con[1:]])
        # Positive atom constructions with and without an early signal.
        E=np.arange(801)/50
        H=np.stack([(np.exp(-k*E)+np.exp((k-5)*E))/(1+np.exp(-5*E)) for k in range(3)])
        r=2*np.sin(E)*np.tanh(2.5*E)
        for sign in (1,-1):
            q=linprog(r*sign,A_eq=H,b_eq=[x[0] for x in t])
            assert q.success and np.max(abs(H@q.x-np.array([x[0] for x in t])))<1e-7
            print(name,'axis3 R(1) %.7g'%(q.x@r),'atoms',' '.join('%.2f@%.8g'%(E[j],q.x[j]) for j in np.where(q.x>1e-9)[0]))
def run(y):
    ld=y[:,0];w=np.exp(-2*(ld-ld.min()));w/=w.sum()
    print('n',len(y),'plaquette %.8g ESS %.5g max %.6g'%(w@y[:,1],1/(w@w),w.max()))
    g=y[:,2:2+N];c=y[:,2+N:].reshape(-1,N,N)
    clock(g,c,w)
    for b in (1,len(w)):
        t=w[:b]/w[:b].sum()
        G=g[:b]-t@g[:b];pair=np.tensordot(t,c[:b],axes=1)
        print('matrix',b)
        test('mixed',pair)
        test('density',pair+(G.T*t)@G)
        if b>1:size(pair)
Y=np.vstack([np.fromfile(sys.argv[1]+'/'+str(i)+'.bin',dtype='<f8').reshape(96,-1) for i in range(2)])
for y in (Y[:96],Y[96:],Y):run(y)
