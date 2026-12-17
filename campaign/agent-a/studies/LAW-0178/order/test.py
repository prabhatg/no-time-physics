from pathlib import Path
import math,json,sys,shutil,tempfile,subprocess
from collections import Counter
from itertools import product
import numpy as np

def isolate(mode,records,rng):
    idx=rng.permutation(len(records))
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy('reader.py',tmp)
        stream=''.join(json.dumps([mode,records[i]])+'\n' for i in idx)
        values=subprocess.check_output([sys.executable,'-IB','reader.py'],cwd=tmp,text=True,input=stream)
    out=[json.loads(s) for s in values.splitlines()]
    assert len(out)==len(records)
    return [out[j] for j in np.argsort(idx)]

def clocks(fp):
    H=np.eye(4)-np.ones((4,4))/2 # signed phases absorbed into tags
    R=np.kron(H,np.eye(2))
    tag=np.eye(8)
    tag[[0,1]]=tag[[1,0]]
    assert np.array_equal(tag@tag,np.eye(8)) and np.array_equal(R@R,np.eye(8))
    src=np.eye(8)[0]
    tagged=tag@R@src
    back=R@tagged
    seen=float(tagged[::2]@tagged[::2])
    print('seen per event',seen,'reverse return with tag',back[:2]@back[:2],'undo',np.array_equal(R@tag@tagged,src))
    assert seen==.75 and back[:2]@back[:2]==.625
    rng=np.random.default_rng(178391)
    N=65536
    p=(H[0,0]*H[0,0])**4 # two original and two tap collisions per return
    a=[[int(rng.binomial(N,p**n)),N] for n in range(9) for _ in range(48)]
    out=np.array(isolate('route',a,rng))
    truth=np.repeat(np.arange(9),48)
    for i,r in enumerate(a):
        print(json.dumps(['route',int(truth[i]),r,out[i].tolist()]),file=fp)
    for j in [0,1]:
        table=np.zeros((9,9),int)
        np.add.at(table,(truth,out[:,j]),1)
        print('route',j,'correct',np.trace(table),'/ 432',table,sep='\n')
    rng=np.random.default_rng(178392)
    raw=[(int(t),n,int(rng.binomial(n,seen))) for t,ns in json.load(open('counts.json')).items() for n in ns]
    est=isolate('count',[k for t,n,k in raw],rng)
    for r,e in zip(raw,est):
        print(json.dumps(['count',r,e]),file=fp)
    for T in (20,30,40):
        err=np.array([[(24*n/math.pi)**.25,*e] for (t,n,k),e in zip(raw,est) if t==T])/T-1
        print('T',T,'bias SEM RMS, passive raw corrected')
        print(np.round(np.stack((err.mean(0),err.std(0,ddof=1)/len(err)**.5,(err**2).mean(0)**.5)),8))
    print('ideal raw bias',round(seen**.25-1,9))

def stats(A):
    N=len(A)
    def bits(M):return [int.from_bytes(row.tobytes(),'little') for row in np.packbits(M,axis=1)]
    future,past=bits(A),bits(A.T)
    hist=Counter()
    # Number of chains with a given middle edge
    four=0
    for i,row in enumerate(A):
        for j in np.flatnonzero(row):
            hist[(future[i]&past[j]).bit_count()]+=1
            four+=past[i].bit_count()*future[j].bit_count()
    c=[sum(hist.values()),sum(i*n for i,n in hist.items()),four]
    x=np.ones(N,np.int64)
    for n in c:
        x=A@x
        assert n==x.sum()
    return [N,c,dict(sorted(hist.items()))]

def layers(comps,N):
    A=np.zeros((N,N),bool)
    beg=0
    for comp in comps:
        end=beg+sum(comp)
        assert end<=N
        for n in comp:
            A[beg:beg+n,beg+n:end]=True
            beg+=n
    print('components',comps,'isolates',N-beg)
    return A

def diamond(rng,N):
    t=(1-rng.random(N)**.25)*.5*rng.choice([-1,1],N)
    x=rng.normal(size=(N,3))
    x*=((.5-abs(t))*rng.random(N)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    dt=t[None,:]-t[:,None]
    r2=sum((y[None,:]-y[:,None])**2 for y in x.T)
    return (dt>0)&(dt**2>r2)

def slab(L,n):
    a,b=([u for u in product(range(2*L),repeat=3) if sum(x%2 for x in u)==j] for j in [1,2])
    w=len(a)
    r=abs(np.array(a)[:,None,:]-np.array(b)[None,:,:])
    D=np.minimum(r,2*L-r).sum(2)==1
    assert (D.sum(0)==4).all() and (D.sum(1)==4).all()
    A=np.zeros((n,w,n,w),bool)
    blocks=[D,D.T]
    for i in range(n-1):
        # transitive closure by layer separation, reusing parity
        if i==0: paths=blocks
        else: paths=[p@blocks[(k+i)%2] for k,p in enumerate(paths)]
        for j in range(n-i-1):
            A[j,:,j+i+1,:]=paths[j%2]
    return A.reshape(n*w,n*w)

def geometry(fp):
    N=1024
    rng=np.random.default_rng(178393)
    cases={'diamond%d'%i:stats(diamond(rng,N)) for i in range(24)}
    u,v,w=sorted(np.roots([1,-1,.25,-1/84]))
    parts=[]
    for m in [205]*4+[204]:
        i,j=[round(float(a)*m) for a in [u,v]]
        parts.append([i,j,m-i-j])
    cases['three']=stats(layers(parts,N))
    x=(1/705600)**.25
    y=(1/2100-4*x**3)**(1/3)
    z=(1/20-6*x*x-3*y*y)**.5
    print('weights',x,y,z)
    cases['four']=stats(layers([[round(a*N)]*k for a,k in [(x,4),(y,3),(z,2)]],N))
    for n in [4,8,12,16]:
        cases['slab%d'%n]=stats(slab(4,n))
    results=isolate('geometry',list(cases.values()),rng)
    rates=[]
    for (label,r),e in zip(cases.items(),results):
        print(json.dumps([label,r,e]),file=fp)
        m,c,h=r
        q=[v/math.comb(m,j) for j,v in enumerate(c,2)]
        sizes=len(h)-int(0 in h)
        if label.startswith('diamond'):
            rates.append(q+[sizes])
        if not label.startswith('diamond') or not e[-1]:
            print(label,m,*['%.9f'%v for v in q],sizes,e,'naive T4 %.5f'%(24*m/math.pi)**.25)
    rates=np.array(rates)
    print('flat mean SEM min max')
    for line in [rates.mean(0),rates.std(0,ddof=1)/24**.5,rates.min(0),rates.max(0)]:
        print(*['%.9f'%v for v in line])
    print('flat passes',np.array(results[:24])[:,1:].sum(0))
if __name__ == '__main__':
  with open(sys.argv[1],'w') as fp:
    clocks(fp)
    geometry(fp)
