"""Direct boundary equations and state vector with explicit defect and history."""
import json
import numpy as np
from itertools import product
from functools import lru_cache

@lru_cache(None)
def reflect(x,u,d):
    k=np.arccos(-x*.5)
    # Unknowns: reflection, terminal amplitude and pendant amplitude
    v=np.sqrt(u)
    if u:
        mat=[[-1,1,0],[np.exp(1j*k),x,-v],[0,-v,x]]
        rhs=[1,-np.exp(-1j*k),0]
    else:
        mat=[[-1,1],[np.exp(1j*k),x]]
        rhs=[1,-np.exp(-1j*k)]
    r=np.linalg.solve(mat,rhs)[0]*np.exp(2j*d*k)
    assert abs(abs(r)-1)<1e-12
    return r
def scatter(case,x,y,variant):
    u,w,mode,d,m,t=case
    A=np.eye(4)
    A[1:3,1:3]=np.array([[1,1],[1,-1]])/np.sqrt(2)
    # dimensions: rail pair, history register, defect
    a=np.full((4,1,1),.5+0j)
    if t: a=np.pad(a,((0,0),(0,0),(0,1)))
    if mode=='finite': a=np.pad(a,((0,0),(0,1),(0,0)))
    X=np.diag([reflect(x,0,0)]*2+[reflect(x,u,d)]*2)
    Y=np.diag([reflect(y,0,0),reflect(y,.64,0)]*2)
    arr=[X,Y]
    mask=3
    frame=np.eye(4)
    receipt=0
    rows=[]
    for step in range(8):
        # Each queued arrival acts on its own carrier only. First two already present.
        queue=[] if step==0 else ([0,1] if not variant else [1,0])
        while mask!=3:
            bit=queue.pop(0)
            assert not (mask & (1<<bit))
            G=np.diag(np.exp(1j*np.arange(1,5)*(.57+step+bit))) if variant==2 else np.eye(4)
            a=np.einsum('ij,jkl->ikl',G@arr[bit]@frame.conj().T,a)
            frame=G
            mask|=1<<bit
        assert not queue
        a=np.einsum('ij,jkl->ikl',A@frame.conj().T,a)
        frame=np.eye(4)
        mask=0
        receipt+=1
        if mode=='export':
            a=np.pad(a,((0,0),(0,a.shape[1]),(0,0)))
            a[2:]=np.roll(a[2:],a.shape[1]//2,axis=1)
        elif mode=='finite': a[2:]=a[2:,::-1].copy()
        if t: a[2:]=a[2:,:,::-1].copy()
        p=(abs(a)**2).sum(axis=(1,2))
        assert abs(sum(p)-1)<1e-12
        J=[]
        for mass,de,signs in [(5,x,[-1,-1,1,1]),(7,y,[-1,1,-1,1])]:
            mu=1/(1/mass+1/(2*mass))
            q=np.sqrt(2*mu*(8+de-6))
            assert abs(q*q/(2*mass)+q*q/(4*mass)+6-(8+de))<1e-12
            J.append(m*q*(p@signs))
        rows.append([*p,p[1]-p[2],*J,p[2]+p[3]])
        yield np.array(rows[-1]),a.transpose(1,0,2).reshape(a.shape[1],-1).copy()
def entropy(v):
    v=v[v>1e-14]
    return float(-v@np.log(v))
def evaluate(case,variant):
    u,w,mode,d,m,t=case
    total=np.zeros((8,8))
    tapes=[[] for _ in range(8)]
    for i,j in product([0,1,2],repeat=2):
        weight=[1,2,1][i]*[1,2,1][j]/16
        for n,(row,M) in enumerate(scatter(case,(i-1)*w,(j-1)*w/2,variant)):
            total[n]+=weight*row
            if not variant and w==.6 and d==0 and m==1 and not t and mode!='closed':
                tapes[n].append(np.sqrt(weight)*M)
    log=[]
    rows=[]
    alive=1.
    lost=0.
    for n,v in enumerate(total):
        if tapes[n]:
            M=np.hstack(tapes[n])
            rho=M@M.conj().T
            assert abs(np.trace(rho)-1)<1e-12
            log.append([n+1,alive,entropy(np.linalg.eigvalsh(rho)),entropy(rho.diagonal().real)])
        row=np.insert(v*alive,4,lost)
        assert abs(row[:5].sum()-1)<1e-12
        rows.append(row.tolist())
        lost+=alive*(2*63+1)/4096
        alive*=3969/4096
    return np.array(rows),log
if __name__=='__main__':
    outputs=[]
    logs=[]
    tests=[]
    for c,_ in json.load(open('locked.json')):
        a,l=evaluate(c,0)
        tests.append([float(abs(evaluate(c,i)[0]-a).max()) for i in [1,2]])
        outputs.append([c,a.round(13).tolist()])
        if l: logs.append([c,l])
    json.dump(outputs,open('observed.json','w'))
    json.dump(logs,open('entropy.json','w'))
    print('order and frame max',np.max(tests,axis=0))
