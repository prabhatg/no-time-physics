"""Five-state cover model. A readout is inclusive, B contracts hidden sinks."""
import numpy as np, sys, gzip, io, math
from functools import lru_cache
from bisect import bisect_left
from capacity import graph
from scipy.linalg import expm
from pathlib import Path

letters=np.array([(-1,1),(0,0),(1,-1),(1,0),(-1,0)])
charges=letters.sum(axis=1)
n=letters[:3,0]
def H(m,R,q):
    return np.diag(2*m*abs(n)+.5*R*(q+n)**2)-.5*(np.eye(3,k=1)+np.eye(3,k=-1))
def static(m,R,q):
    ev,V=np.linalg.eigh(H(m,R,q))
    p=V[:,0]**2
    return ev[0],(1-2*p@abs(n))/R,p@(q+n)
print('static mass response',static(0,1,0)[1])
for q in (.25,.5,1):
    print('tension',q,static(.02,1,q)[0]-static(.02,1,0)[0])
for m in [1,2]:
    print('mass',m,'R, field',[(R,float(static(m,R,1)[2])) for R in range(1,12,2)])
ham=H(.7,1,1)
evals,vecs=np.linalg.eigh(ham)
bare=np.array([0.,1.,0.])
for q in [0,.25,.5,1]:
    f=q+letters[:,0]
    assert np.array_equal(f-q,letters[:,0]) and np.array_equal((q+charges)-f,letters[:,1])
@lru_cache(None)
def sectors(k):
    if not k:return (1,)
    return tuple(np.convolve(np.array(sectors(k-1),dtype=object),[1,3,1]))
@lru_cache(None)
def ability(a,b):
    x,y=sectors(a),sectors(b)
    assert sum(x)==5**a and sum(y)==5**b
    iso=all(abs(s)<=b and x[s+a]<=y[s+b] for s in range(-a,a+1))
    assert iso==(a<=b)
    return int(iso),int(x==y)
def height(p):
    r=[]
    for y in p:
        idx=bisect_left(r,y)
        if idx==len(r):r.append(y)
        else:r[idx]=y
    return len(r)
def experiment(p):
    N=len(p)
    h=height(p);raw=h/math.sqrt(N/4)
    T=raw+1.7711*N**(1/6)/math.sqrt(N/4)
    dt=T/h
    U=expm(-1j*dt*ham)
    G=np.eye(5,dtype=complex);G[:3,:3]=U
    assert np.max(abs(G*charges-G*charges[:,None]))<1e-12
    assert np.max(abs(G.conj().T@G-np.eye(5)))<1e-12
    I,J=graph(p)
    IN=[[] for _ in range(N+2)];OUT=[[] for _ in range(N+2)]
    for e,(i,j) in enumerate(zip(I,J)):
        IN[j].append(e);OUT[i].append(e)
    val=[(len(IN[v]),len(OUT[v])) for v in range(1,N+1)]
    iso,uni=np.mean([ability(*t) for t in val],axis=0)
    def run(order):
        state=[None]*len(I);lost=[]
        for e in OUT[0]:state[e]=(0,bare)
        for v in order:
            src=[state[e] for e in IN[v]];dest=OUT[v]
            lost.extend(src[len(dest):])
            for j,e in enumerate(dest):
                k,w=src[j] if j<len(src) else (0,bare)
                state[e]=(k+1,U@w)
        end=[state[e] for e in IN[-1]]
        return sorted(end,key=lambda z:z[0]), sorted(lost,key=lambda z:z[0])
    tip,sinks=run(range(1,N+1))
    tip2,sinks2=run(np.argsort(p)+1)
    assert len(sinks)==sum(max(a-b,0) for a,b in val)
    assert len(tip)+len(sinks)==len(OUT[0])+sum(max(b-a,0) for a,b in val)
    # Independent history contraction by diagonalizing the chain transfer.
    amps=(np.exp(-1j*dt*np.outer(np.arange(h+1),evals))*vecs[1])@vecs.T
    for r,s in [(tip,tip2),(sinks,sinks2)]:
        assert len(r)==len(s)
        for (k,w),(l,z) in zip(r,s):
            assert l==k and np.linalg.norm(w-z)<1e-11
            assert np.linalg.norm(w-amps[k])<1e-11
    def score(t,s):
        return np.mean([abs(x[0])**2+abs(x[2])**2 for _,x in t]),math.fsum(math.log(abs(x[1])**2) for _,x in s)
    prob,logD=score(tip,sinks)
    assert max(abs(np.array(score(tip2,sinks2))-[prob,logD]))<1e-10
    alt=score(*[[(k,amps[k]) for k,_ in group] for group in (tip,sinks)])
    assert max(abs(np.array(alt)-[prob,logD]))<1e-10
    logA=math.fsum(math.log(np.vdot(x,x).real) for k,x in tip+sinks)
    assert abs(logA)<1e-10
    D=math.exp(logD)
    assert 0<=D<=1+1e-10
    return (raw,T,iso,uni,len(sinks),prob,logD,D,D*prob),val
valences=set()
rng=np.random.default_rng(317672)
print('N boost raw corrected iso unitary sinks P logD D joint')
buf=io.BytesIO()
with gzip.GzipFile(fileobj=buf,mode='wb',mtime=0) as z:
    def row(*v):z.write((' '.join(map(str,v))+'\n').encode())
    row('N boost index raw corrected iso unitary sinks P logD D joint ranks valences(in:out)')
    for N in [32,128,512]:
        mx=0
        for boost in [1,4,16]:
            rows=[]
            for j in range(96):
                x=rng.uniform(0,4,(N,2))
                def order(x):return x[x[:,0].argsort(),1].argsort().argsort()+1
                p=order(x*[boost,1/boost])
                assert np.array_equal(p,order(x))
                r,val=experiment(p);rows.append(r);valences.update(u for v in val for u in v)
                row(N,boost,j,*('%.10g'%t for t in r),','.join(map(str,p)),','.join('%d:%d'%v for v in val))
            mean=np.mean(rows,axis=0);se=np.std(rows,axis=0,ddof=1)/np.sqrt(len(rows))
            print(N,boost,'mean',*('%.8e'%v for v in mean))
            print(N,boost,'se',*('%.8e'%v for v in se))
            print('below threshold',sum(r[5]<=1e-6 for r in rows))
            if boost==1:ref,err=mean,se
            else:mx=max(mx,max(abs(ref-mean)/np.maximum(1e-100,np.hypot(err,se))))
        print('max z',mx)
    for k in range(1,1+max(valences)):
        row('sector',k,*sectors(k))
path=Path('orders.txt.gz')
if '--write' in sys.argv:path.write_bytes(buf.getvalue())
saved=gzip.decompress(path.read_bytes()).decode().splitlines()
fresh=gzip.decompress(buf.getvalue()).decode().splitlines()
assert len(saved)==len(fresh)
for j,(s,t) in enumerate(zip(saved,fresh)):
    if j==0 or s.startswith('sector'):assert s==t;continue
    a=s.split();b=t.split()
    assert a[:3]==b[:3] and a[-2:]==b[-2:]
    assert np.allclose(np.array(a[3:-2],float),np.array(b[3:-2],float),rtol=2e-8,atol=1e-14)
