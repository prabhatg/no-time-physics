"""Independent BFS with real hoppings in the phase-unwound basis."""
import numpy as np, scipy.sparse as sp, scipy.linalg as la,json
from scipy.sparse.linalg import expm_multiply
from larger import fresh
import cases as c
def construct(config,N,star=False):
    _,s,x,b,l=config
    current=[None,(0,0,0,0)]
    pos={k:i for i,k in enumerate(current)}
    tr=[(0,1,c.pump),(1,0,c.pump)]
    obs=[]
    for a,node in enumerate(current):
        def link(nextnode,h):
            if nextnode not in pos:
                pos[nextnode]=len(current)
                current.append(nextnode)
            tr.extend([(a,pos[nextnode],h),(pos[nextnode],a,h)])
        if node is None:
            obs.append([0]*7);continue
        w,v,t,label=node
        if w==0:link((1,1,t,label),c.stores[0])
        if t==0:link((w,v,1,label),c.stores[1])
        values=[float(label==j) for j in range(1,4)]+[float(min(w,v,t)>2),0.,0.,0.]
        shift=0.
        for i,m in enumerate(node[:3]):
            if m>=2:
                u=[1,-2,1][i]*np.sign(s)
                values[4]+=u
                shift+=.75*u*u/c.mass[i]/l
                shift+=[-.11,0,.11][i] if m==2 else .031*(min(1,m-3) if star else m-3)
            if m>2:values[5]+=6
            if m>3:values[6]+=2
            if m==0 or m==N or star and m>3: continue
            rate=c.hop[i]
            if m<=2:rate*=(1+[.48,-.42,.17][i]*s*b)/np.sqrt(l)
            branches=range(4,N+1) if star and m==3 else [m+1]
            for u in branches:
                y=list(node)
                y[i]=u
                if m==2:y[3]=label or i+1
                link(tuple(y),rate/np.sqrt(len(branches)))
        tr.append((a,a,shift))
        obs.append(values)
    r,k,h=zip(*tr)
    return sp.csr_matrix((h,(r,k))),np.array(obs),pos
def checkstar(config,rng):
    F,V,I=construct(config,10,True)
    H,B,J=construct(config,4)
    emb=np.zeros((len(I),len(J)))
    for n,i in I.items():
        small=None if n is None else tuple(min(x,4) for x in n[:3])+(n[3],)
        m=sum(x>=4 for x in n[:3]) if n else 0
        emb[i,J[small]]=7**(-m/2)
        assert np.array_equal(V[i],B[J[small]])
    assert np.max(abs(emb.T@emb-np.eye(len(J))))<1e-10
    vec=rng.normal(size=(len(J),4))+1j*rng.normal(size=(len(J),4))
    err=np.max(abs(F@(emb@vec)-emb@(H@vec)))
    full=np.max(abs(F@emb-(H.T@emb.T).T))
    assert max(err,full)<1e-10
    local=np.diag([0.]+[.031]*7)
    local[0,1:]=local[1:,0]=c.hop[0]/np.sqrt(7)
    U=np.zeros((8,2));U[0,0]=1;U[1:,1]=1/np.sqrt(7)
    assert np.max(abs(local@U-U@(U.T@local@U)))<1e-10
    return len(I),len(J),float(err),float(full)
def run(config,n,locked):
    H,ops,labels=construct(config,n)
    e,U=la.eigh(H.toarray(),driver='evr')
    assert min(np.diff(e))>1e-10
    p=np.sum((U*U[0])**2,axis=1)
    assert abs(p.sum()-1)<1e-9
    f=p@ops
    _,s,x,b,l=config
    theta=sum(q*(x+s*b*a) for q,a in zip(c.angles,(.6,-.5,.3)))
    a=np.zeros(len(e));a[0]=1
    def direct(nodes):
        u,w=np.polynomial.legendre.leggauss(nodes)
        # independent integrations over 64 two-unit intervals
        seeds=expm_multiply(-1j*H,a,start=0,stop=126,num=64)
        prob=[]
        for t in u+1:
            wave=expm_multiply(-1j*t*H,seeds.T,traceA=-1j*t*H.diagonal().sum())
            assert max(abs(np.sum(wave.conj()*(H@wave),axis=0)))<1e-7
            prob.append(np.mean(ops[:,3]@(abs(wave)**2)))
        return np.dot(prob,w)/2
    avg=direct(16)
    pred=dict(first=f[:3].tolist(),triple=f[3],impulse=f[4],store=f[5],reservoir=f[6],
              M=4*f[3]*np.cos(theta),M128=4*avg*np.cos(theta),levels=len(e))
    dev=max(float(np.max(abs(np.subtract(locked[k],v)))) for k,v in pred.items())
    assert dev<1e-7
    pred.update(error=dev,M85=pred['M']*.85**3,gap=min(np.diff(e)))
    return pred
if __name__=='__main__':
    rng=np.random.default_rng(9002)
    locked=json.load(open('large-lock.json'))
    print(json.dumps([dict(star=checkstar(case,rng),rows=[run(case,n,x) for n,x in zip((6,10,4),pred)]) for case,pred in zip(fresh,locked)],indent=2))
