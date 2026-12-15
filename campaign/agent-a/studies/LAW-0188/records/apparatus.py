"""Order-selected interferometers and independent circulation and supply controls."""
import numpy as np
from shared import get,phase,D,Ns,reps
from common import covers
from math import exp
eta=exp(-1/16)
K=3
def geom(d,n,r):
    p,R=get(d,n,r)
    a=np.zeros((n+2,d))
    a[1:-1]=p;a[-1,0]=2
    H=np.zeros((n+2,n+2),bool)
    H[1:-1,1:-1]=R
    H[0,1:]=True;H[:-1,-1]=True
    return H,covers(H),phase(a)

def pair(h,l,m,lo,hi):
    def trace(skip):
        score=np.full(len(l),-1)
        step=np.full(len(l),-1)
        score[hi]=0
        for i in np.argsort(h.sum(axis=1)):
            if i in skip:continue
            js=np.flatnonzero(l[i] & (score>=0))
            if len(js):
                mx=score[js].max()
                best=js[score[js]==mx]
                j=best[m[best].argmax()]
                score[i]=1+score[j];step[i]=j
        if score[lo]<0:return []
        v=[lo]
        while v[-1]!=hi:v.append(int(step[v[-1]]))
        return v
    a=trace(set()); b=trace(set(a[1:-1]))
    if not b:return []
    assert set(a)&set(b)=={lo,hi}
    assert all(l[p[:-1],p[1:]].all() for p in (a,b))
    return [a,b]

def ranks(h):
    # Two legal topological orderings.
    a=h.sum(axis=0)
    b=-h.sum(axis=1)
    for z in (a,b):
        t=z.argsort(kind='stable').argsort()
        assert np.all((t[:,None]<t)[h])
        yield t

def ang(w,p):return np.sum(w[p[:-1],p[1:]])
def serial(routes,w,timing):
    # Topologically execute the two independent frontiers in temporal order.
    events=[]
    for j,p in enumerate(routes):
        for i,k in zip(p,p[1:]):
            events.append((timing[k],j,i,k))
    z=np.ones(2,complex);ticks=np.zeros(2,int)
    loc=[p[0] for p in routes]
    for _,j,i,k in sorted(events):
        assert loc[j]==i
        z[j]*=np.exp(1j*w[i,k])*np.sqrt(eta)
        loc[j]=k;ticks[j]+=1
    return z,ticks

def circuits(d,n,r):
    h,l,w=geom(d,n,r)
    order=list(ranks(h))
    out=[]
    for seed in (7,8):
        rng=np.random.default_rng([188,seed,d,n,r])
        m=rng.random(n+2)
        uv=pair(h,l,m,0,n+1)
        perm=rng.permutation(n+2)
        i,j=perm.argsort()[[0,n+1]]
        p2=pair(h[perm][:,perm],l[perm][:,perm],m[perm],i,j)
        assert [perm[x].tolist() for x in p2]==uv
        if not uv:
            out.append(None);continue
        A,B=uv
        a,b=len(A)-1,len(B)-1
        loop=ang(w,A)-ang(w,B)
        g=rng.normal(size=n+2)
        wg=w+g[None,:]-g[:,None]
        assert abs(loop-(ang(wg,A)-ang(wg,B)))<1.e-12
        nwork=[]
        for t in order:
            z,ticks=serial(uv,w,t)
            assert list(ticks)==[a,b]
            assert abs(z[0]*z[1].conjugate()-np.exp(1j*loop)*eta**((a+b)/2))<1e-12
            assert all(np.diff(t[p]).sum()==n+1 for p in uv)
            nwork.append(sum(np.sum(eta**t[p[:-1]]) for p in uv)/2)
        out.append((a,b,loop,*nwork))
    return out

def factor(a,b,q,width,control='carry',cut=K):
    k=np.arange(-cut,cut+1-q)
    cost=np.abs(2*q*k+q*q)
    if control=='carry':f=np.maximum(0,1-(a+b)*cost/width)
    elif control=='local':f=np.maximum(0,1-cost/width)**(a+b)
    elif control=='separate':f=(cost==0)
    elif control=='broad':f=np.ones_like(k)
    elif control=='background':return 1.
    elif control=='leaked':return 0.
    else:raise ValueError(control)
    return sum(f)/(2*cut+1)

def optimum(length,q,width):
    # Only endpoints of positive-weight edges need be retained.
    bound=width//(2*length*q)+q+2
    k=np.arange(-bound,bound+1-q)
    f=np.maximum(0,1-length*np.abs(2*q*k+q*q)/width)
    assert f[0]==f[-1]==0
    mat=np.diag(f/2,q)+np.diag(f/2,-q)
    val=np.linalg.eigvalsh(mat)[-1]
    assert val<1+1e-12
    if width<=length:assert abs(val-(.5 if q==2 else 0))<1e-12
    return val

def ent(prob):
    assert abs(sum(prob)-1)<1e-10 and min(prob)>-1e-12
    return -sum(x*np.log(x) for x in prob if x>0)

def probes(route,q,width=64,control='carry',buffer=False):
    if route is None:return np.zeros(6)
    a,b,loop,*_=route
    survival=(eta**a+eta**b)/2
    # Extra neutral storage delay has attenuation, but makes no electric shifts.
    if buffer:survival=eta**a
    envelope=survival if buffer else eta**((a+b)/2)*exp(-abs(a-b)/4)
    cross=envelope*factor(a,b,q,width,control)*np.exp(1j*q*loop)
    assert abs(cross)<=survival+1e-12
    ports=[(survival+x*cross.real)/4 for x in [1,-1,-1,1]]
    assert abs(ports[0]+ports[1]-survival/2)<1.e-12
    loss=[eta**j*(1-eta)/2 for length in (a,b) for j in range(length)]
    if buffer:loss.extend(eta**j*(1-eta)/2 for j in range(b,a))
    work=0 if control=="background" else q*q*(2-eta**a-eta**b)/(2*(1-eta))
    return np.array([survival,cross.real,cross.imag,work,ent([1-survival,*ports]),ent([*loss,*ports])])

if __name__=='__main__':
    print('# d n rep seed a b loop rank1work rank2work')
    for d in D:
        for n in Ns:
            for r in reps:
                for seed,y in enumerate(circuits(d,n,r),7):
                    if y is None:print(d,n,r,seed,0,0,0,0,0)
                    else:print(d,n,r,seed,*y[:2],*('%.12g'%z for z in y[2:]))
