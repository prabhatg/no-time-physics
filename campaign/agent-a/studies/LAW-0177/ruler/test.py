"""External evaluator. Reconstruct LAW-0176 orders, then run two isolated readers."""
import numpy as np
import json,subprocess,sys,tempfile,shutil
from pathlib import Path

rg=np.random.default_rng(175386)
sample=np.random.default_rng(177091)
other=np.random.default_rng(177092)
shuffle=np.random.default_rng(177093)
eta=np.array([1.,-1.,-1.,-1.])
axis=np.eye(4)
frame=np.vstack((axis,-axis))*[.08,.115,.115,.115]
center=np.array([[0]*4,[.018,.055,.025,.025],[.01,.04,-.03,.03]])
spread=np.array([[0,.12,0,0],[0,.12,0,0],[.035,.06,.08,.06]])
queries=np.stack([center+spread/2,center-spread/2],axis=1).reshape(-1,4)

def draw(g,d,n):
    t=.5*(1-g.random(n)**(1/d))*g.choice([-1,1],n)
    r=g.normal(size=(n,d-1))
    r*=((.5-abs(t))*g.random(n)**(1/(d-1))/np.linalg.norm(r,axis=1))[:,None]
    return np.column_stack((t,r))

def prior(T):
    # Same mark choices, random calls, chunks and interval test as LAW-0176.
    marks=np.vstack((rg.permutation(frame-.28*axis[0]),queries,rg.permutation(frame+.28*axis[0])))
    N=rg.poisson(np.pi/24*T**4)
    n=np.zeros((22,22))
    cloud=[]
    for start in range(0,N,50000):
        X=draw(rg,4,min(50000,N-start))
        cloud.append(X)
        rel=np.sum(X*X*eta,axis=1)[:,None]+np.sum(marks*marks*eta,axis=1)[None,:]-2*(X*eta)@marks.T>0
        past=rel & (X[:,0,None]<marks[None,:,0])
        n+=(rel & ~past).astype(float).T@past.astype(float)
    return np.vstack(cloud),[int(N)]+[M.astype(int).tolist() for M in (n[:8,14:],n[:8,8:14],n[8:14,14:])]

def stats(X,mode=None,custom=None):
    n=len(X)
    def relation(i,j):
        if custom is not None:
            return custom(i,j)
        if mode is not None:
            return i%mode==j%mode
        delta=X[i]-X[j]
        return delta[:,0]**2>np.einsum('ij,ij->i',delta[:,1:],delta[:,1:])
    def pair(m):
        i=sample.integers(n,size=m)
        j=sample.integers(n-1,size=m)
        j+=j>=i
        return i,j
    a,b=65536,131072
    count=int(relation(*pair(a)).sum())
    i,j=pair(b)
    k=sample.integers(n-2,size=b)
    k+=k>=np.minimum(i,j)
    k+=k>=np.maximum(i,j)
    assert np.all((i!=j)&(i!=k)&(j!=k))
    mask=relation(i,j)
    i,j,k=i[mask],j[mask],k[mask]
    chains=int((relation(i,k)&relation(j,k)).sum())
    return [count,a,chains,b]

def isolate(reader,packets):
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(reader,tmp)
        raw=''.join(json.dumps(a)+'\n' for a in packets)
        response=subprocess.run([sys.executable,'-IB',reader],cwd=tmp,input=raw,text=True,
            stdout=subprocess.PIPE,check=True)
    out=[json.loads(y) for y in response.stdout.splitlines()]
    assert len(out)==len(packets)
    return out

def key(y):
    return json.dumps(y,separators=(',',':'))

if __name__=='__main__':
    ref={line.strip() for line in open('neutral.jsonl')}
    orders=[]
    for T in (20,30,40):
        for _ in range(32):
            X,record=prior(T)
            ref.remove(key(record))
            orders.append((stats(X),4,record,T))
    assert not ref
    for d in range(2,7):
        for _ in range(12):
            orders.append((stats(draw(other,d,32768)),d,None,None))
    for m in [32768,1,10]:
        orders.append((stats(range(32768),m),4 if m==10 else None,None,-m))
    idx=shuffle.permutation(len(orders))
    pred=isolate('infer.py',[orders[j][0] for j in idx])
    result={int(i):p for i,p in zip(idx,pred)}
    jdx=shuffle.permutation(96)
    readings=isolate('reader.py',[[result[i][0],*orders[i][2]] for i in jdx])
    reading={int(i):p for i,p in zip(jdx,readings)}
    with open(sys.argv[1],'w') as out:
        for i in idx:
            print(key([orders[i][0],result[i],orders[i][2],reading.get(i)]),file=out)
    print('neutral packets matched bijectively',96)
    passed=True
    for name,group in [('prior',range(96))]+[(f'held {j+2}',range(96+j*12,108+j*12)) for j in range(5)]:
        n=len(group)
        rates=np.array([orders[i][0] for i in group])
        p=rates[:,0]/rates[:,1]
        q=rates[:,2]/rates[:,3]
        correct=sum(result[i][0]==orders[i][1] for i in group)
        accepted=sum(result[i][1] is True for i in group)
        baseline=sum(orders[i][1]==4 for i in group)
        print(name,'correct, accepted, always4, total',correct,accepted,baseline,n,
              'p mean SEM min max, q mean SEM min max',*['%.7f'%v for a in [p,q] for v in (a.mean(),a.std(ddof=1)/n**.5,a.min(),a.max())])
        passed &= correct==accepted==n
    for i,name in enumerate(['antichain','total','ten chains'],156):
        c,m,b,k=orders[i][0]
        print(name,'p q %.7f %.7f'%(c/m,b/k),'pred',result[i])
        passed &= result[i]==([4,False] if i==158 else [None,None])
    target=np.r_[1,np.sqrt(-np.sum(eta*spread**2,axis=1))]
    old=np.array([[.00149131,.05339176,.06444325,.05686526],
                  [.00072354,.02463204,.03285985,.03123274],
                  [.00046364,.01424146,.01635417,.01577978]])
    for a,T in enumerate((20,30,40)):
        estimates=np.asarray([reading[i] for i in range(96) if orders[i][3]==T],dtype=float)
        errors=estimates/T/target-1
        missing=np.sum(~np.isfinite(errors))
        losses=np.where(np.isfinite(errors),errors**2,1)
        rms=np.sqrt(losses.mean(0))
        se=losses.std(axis=0,ddof=1)/(2*rms*np.sqrt(len(losses)))
        print(T,'misses',missing,'relative RMS then delta SEM',*['%.9f'%v for v in np.r_[rms,se]])
        passed &= missing==0 and np.max(abs(old[a]-rms))<1e-8
    assert passed
