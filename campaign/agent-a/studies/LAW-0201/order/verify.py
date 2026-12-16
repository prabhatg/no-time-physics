"""Direct independent relation, closure, finite-field and integer gate reconstruction."""
from common import sample
import numpy as np
from scipy.sparse import csr_matrix
from json import load
from collections import Counter
with open('witness.json') as f:
    records,totals=load(f)
def alternative(d,n):
    x,r=sample(d,n,188000,'fixed')
    a=np.rint(x*10**7).astype(np.int64)
    positive=a[:,0,None]<a[:,0]
    b=(a[:,0,None]-a[:,0])**2
    for u in a.T[1:]:b-=(u[:,None]-u)**2
    assert np.array_equal(positive&(b>0),r)
    # Alternative topological order, tie-breaking in reverse scan order.
    f=np.lexsort((-np.arange(n),r.sum(0)))
    a=a[f];r=r[f][:,f]
    past=[]
    for u in r.T:
        past.append(int.from_bytes(np.packbits(u,bitorder='little').tobytes(),'little'))
    c=np.zeros_like(r)
    for i,z in enumerate(past):
        while z:
            j=z.bit_length()-1
            assert j<i
            c[j,i]=True
            z=z^(1<<j)
            z=z&~past[j]
    return a,r,c
def check_support(r,c):
    p=1000000007
    checks=[]
    out=csr_matrix(c)
    # Reverse walk from future to past. Sum over first edges.
    for num in [1,3]:
        n=len(c)
        w=np.zeros((n,n,2),dtype=np.int64)
        k= (num*pow(5120 if num==1 else 25600,-1,p))%p
        for i in reversed(range(n)):
            kids=out.indices[out.indptr[i]:out.indptr[i+1]]
            h=w[kids].sum(axis=0)%p
            w[i]=(h @ np.array([[3,-4],[4,3]],'int64') %p)*k%p
            assert np.array_equal(w[i,:,0]!=0,r[i])
            assert np.array_equal(w[i,:,1]!=0,r[i])
            assert np.array_equal((2*w[i,:,0]*w[i,:,1])%p!=0,r[i])
            w[i,i,0]=1
        checks.append((w.sum(axis=(0,1))%p).tolist())
    return checks
def counts(a,r):
    events=[];pairs=[];groups=[]
    for j in range(4):
        t=a[:,0]-10000000
        u=a[:,1]-7400000*int(j==3)
        h=2400000 if j==3 else 4800000
        b=2400000*(int(j==1)-int(j==2))
        ok=abs(t)<h
        for s in (-1,1):
            y=(h-s*t)**2-u**2-2*b*b-(a[:,2:]**2).sum(axis=1)
            z=2*u*b*s
            ok&=np.array([m>0 if k==0 else
                    (m>=0 or m*m<2*k*k) if k>0 else (m>0 and m*m>2*k*k)
                    for m,k in zip(y.tolist(),z.tolist())])
        events.append(int(ok.sum()))
        pairs.append(int(np.count_nonzero(r[ok][:,ok])))
        groups.append(ok)
    for g in groups[:3]:assert not (g&groups[3]).any()
    hlist=[]
    for g in groups:
        m=r[g][:,g].copy()
        k=0
        # Remove each current layer, including isolated events.
        while len(m):
            left=m.any(0)
            assert not left.all()
            m=m[left][:,left]
            k+=1
        hlist.append(k)
    return events,pairs,hlist
def gate(a,b,p):
    if not b:return 0
    num=100**p*a*a
    den=2**p*b*b
    return int(81**p*den<=num<=121**p*den)
assert [(z['d'],z['n']) for z in records]==[(d,n) for d in [2,4] for n in [128,256,512,1024]]
scores=Counter()
bridge=[[0]*3 for _ in range(2)]
for z in records:
    d,n=z['d'],z['n']
    a,r,c=alternative(d,n)
    assert c.sum()==z['edges'] and r.sum()==z['reach']
    assert c.sum(0).max()==z['inmax'] and c.sum(1).max()==z['outmax']
    assert c.sum(0).max()<1024 and c.sum(1).max()<1024
    assert check_support(r,c)==z['residues']
    events,pairs,h=counts(a,r)
    for k,b in enumerate(h[1:3]):
        dt,dr=gate(h[0],b,1),gate(b,h[3],1)
        for j,t in enumerate([dt,dr,dt*dr]):bridge[k][j]+=t
    assert z['counts']==events and z['pairs']==pairs
    for k,(x,y,y2,v) in enumerate((events,pairs),1):
        for s,b in [(1,y),(-1,y2)]:
            i,j=gate(x,b,k*d),gate(b,v,k*d)
            for h,value in enumerate([i,j,i*j]):scores[k,s,h]+=value
for k in [1,2]:
    for s in [1,-1]:assert totals[str((k,s))]==[scores[k,s,h] for h in range(3)]
print('8 histories, two gains, charged and neutral supports verified by first-edge paths')
print('integer gates and disjointness verified, number of reachable pairs',sum(z['reach'] for z in records))

assert bridge==[[3,1,1],[1,1,0]]
print('independent peeling check',bridge)
