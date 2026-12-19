from ring import *
from bisect import bisect_left
from itertools import permutations,product
def cover(p):
    # pile objects ordered by negative tail, reuse largest strictly smaller last value
    z=[];a=[]
    for x in p:
        i=bisect_left(z,-int(x))
        if i==len(z):z.append(-int(x))
        else:z[i]=-int(x)
        a.append(i)
    return np.array(a),len(z)
def longest(p):
    v=[];prev=[];idx=[]
    for j,x in enumerate(p):
        i=bisect_left(v,x)
        prev.append(idx[i-1] if i else -1)
        if i==len(v):v.append(x);idx.append(j)
        else:v[i]=x;idx[i]=j
    a=[];j=idx[-1]
    while j>=0:a.append(j);j=prev[j]
    return np.array(a[::-1])
def wires(p):
    a,w=cover(p);b,z=cover(-p[::-1]);assert w==z
    return np.c_[a,b[::-1]+w],2*w
def run(G,x,r,path=None):
    y=list(x);tr=np.empty(len(G),int)
    if path is None:path=range(len(G))
    for j in path:
        a,b=G[j]
        if r[j]:y[a],y[b]=y[b],y[a]
        tr[j]=2*y[a]+y[b]
    assert sum(x)==sum(y)
    return tr
def small():
    # Normalized sum over every wiring permutation up to 4 and boundary bits.
    # Every routing bit trades the occupations or leaves them unchanged.
    for n in range(1,5):
        m=count=0
        for p in permutations(range(n)):
            p=np.array(p);G,w=wires(p)
            for x in product((0,1),repeat=w):
                seen=set();prob=0
                for r in product((0,1),repeat=n):
                    tr=run(G,x,r)
                    assert np.array_equal(tr,run(G,x,r,p.argsort()))
                    k=sum((tr==1)|(tr==2))
                    count+=1;m+=k
                    if tuple(tr) not in seen:prob+=2.**(-int(k))
                    seen.add(tuple(tr))
                assert prob==1
        print('n paths mean flags',n,count,m/count)
def trial(p,g):
    G,w=wires(p);n=len(p);H=longest(p)
    x=g.integers(2,size=w);r=g.integers(2,size=n)
    tr=run(G,x,r)
    assert np.array_equal(tr,run(G,x,r,p.argsort()))
    k=(tr==1)|(tr==2)
    er=g.integers(2,size=len(H))
    # No missing ticks in k, but the instrument sees only half.
    # Baseline is independent gates with heterogeneous probability 1/2.
    se=4*(er*k[H]).mean()-1
    de=4*(er*g.integers(2,size=len(H))).mean()-1
    tags=np.zeros(w,int);repeat=0
    for i,j in G:
        repeat+=tags[i]==j+1 and tags[j]==i+1
        tags[i]=j+1;tags[j]=i+1
    return [w,len(H),k.sum(),se,de,repeat,np.mean(tr==0),np.mean(tr==3)]
if __name__=='__main__':
    small()
    for n in [64,256,1024,4096]:
        g=np.random.default_rng(325100+n)
        A=np.array([trial(g.permutation(n),g) for _ in range(128)])
        save('flow%d.dat'%n,A)
        print('n means wires H bits bias control repeat empty full',n,fmt(*A.mean(0)))
        print('bit SE, RMS clock independent, iid predicted',fmt(A[:,2].std(ddof=1)/np.sqrt(len(A)),*np.mean(A[:,3:5]**2,axis=0)**.5,np.mean(3/A[:,1])**.5))
