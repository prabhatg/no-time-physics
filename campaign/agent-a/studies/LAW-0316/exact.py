"""Integer graph search, independent min-plus transfer and exact path sum on arbitrary trees."""
from model import *
from math import factorial
from random import Random
def graph():
    L=labels(10)
    moves=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    index={v:j for j,v in enumerate(L)}
    inf=10**5
    d=np.full((len(L),len(L)),inf,dtype=int)
    for i,(p,q) in enumerate(L):
        d[i,i]=0
        for a,b in moves:
            if (j:=index.get((p+a,q+b))) is not None:
                assert (a-b)%3 in (1,2)
                d[i,j]=1
    # Breadth-first layers
    edges=(d==1)
    for i in range(len(L)):
        seen={i};front={i}
        for step in range(1,len(L)):
            front=set(np.where(edges[list(front)].any(0))[0])-seen
            if not front:break
            d[i,list(front)]=step
            seen|=front
        assert len(seen)==len(L)
    assert np.array_equal(d,[[dist(i,j) for j in L] for i in L])
    t=np.array([int(weight(j)*4) for j in L])
    for r in labels(8):
        i=index[r];p,q=r
        seq=[(p,q)]
        while p+q:
            if p>=q:p-=1
            else:q-=1
            seq.append((p,q))
        drops=[weight(a)-weight(b) for a,b in zip(seq,seq[1:])]
        assert all(x>y for x,y in zip(drops,drops[1:]))
        for j,s in enumerate(seq):assert t[d[i]<=j].min()==4*weight(s)
        for R in map(F,['1/4','1','4/3','8/5','2','3']):
            # common multiple for three segments of lengths R/6, 2R/6, 3R/6
            scale=24*R.denominator
            v=np.full(len(L),inf*scale);v[i]=0
            for l in [1,2,3]:
                v=np.min(v[:,None]+d*scale,axis=0)+l*t*R.numerator
            m=F(int((v+scale*d[i]).min()),scale)
            assert m==min(2*j+R*weight(s) for j,s in enumerate(seq))
        log('source',*r,'crossings',*(2/x for x in drops))
    new=2*d.copy()
    u=index[1,1];new[0,u]=new[u,0]=3
    for i in range(len(L)):new=np.minimum(new,new[:,i,None]+new[i])
    for tag,(r,_,_) in cases.items():
        for R in map(F,['1','4/3','3/2','8/5','2','3']):
            i=index[r]
            m=min(int(a)+weight(s)*R for a,s in zip(new[i],L))
            z=min(2*int(a)+weight(s)*R for a,s in zip(d[i],L))
            if tag!='8':assert m==z
            else:assert m==min(F(9,4)*R,3)
            log('rival',tag,R,z,m)
def paths(n,edges):
    ans={0:F(1)}
    for s in range(1,2**n):
        v=sum(ans[s^(1<<i)] for i in range(n) if s>>i&1)
        if s==(1<<n)-1:return v
        cost=sum((a if s>>i&1 else b) for i,j,a,b in edges if ((s>>i)^(s>>j))&1)
        assert cost>0
        ans[s]=v/cost
def predicted(edges):
    return prod((1/a+1/b for i,j,a,b in edges),start=F(1))
from math import prod
def trees():
    rng=Random(316)
    for n in range(2,13):
        u=list(range(1,n+1));r=u[:];rng.shuffle(r)
        for w in [[1]*n,u,u[::-1],r]:
            xs=[F(sum(w[:i]),sum(w)) for i in range(1,n)]
            edges=[(i,i+1,2*(1-x),2*x) for i,x in enumerate(xs)]
            result=paths(n,edges)
            assert result==predicted(edges)
            if w==[1]*n:assert result==F(n**(2*n),2**(n-1)*factorial(n)**2)
            if w==u:t=result
            if w==u[::-1]:assert t==result
            log('chain',n,','.join(map(str,w)),result)
        e=[(rng.randrange(i),i,F(i+1,i+2),F(i+3,i+1)) for i in range(1,n)]
        v=paths(n,e)
        assert v==predicted(e)
        log('branch',n,v)
    e=[(i,(i+1)%3,F(1),F(1)) for i in range(3)]
    log('triangle exact and tree extrapolation',paths(3,e),predicted(e))
    assert paths(3,e)==F(3,2) and predicted(e)==8
def shift():
    for tag,(r,s,R) in cases.items():
        for L in [labels(4),[r,s]]:
            def correction(base):
                energy=lambda a:sum(dist(i,j) for i,j in zip([r]+a,a+[r]))+R*sum(map(weight,a))/3
                e=energy([base]*3)
                return sum(1/(energy([base]*j+[p]+[base]*(2-j))-e) for p in L if dist(p,base)==1 for j in range(3))
            g,h=correction(r),correction(s)
            log('shift',tag,len(L),g,h,(g-h)/(weight(r)-weight(s)))
graph();trees();shift()
