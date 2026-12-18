from histories import neighbors,children,one,C,psi,Z,X,F,branch
from math import comb
weights=lambda j:C(1,j)
d={():one}
for n in range(6):
    z=sum((weights(j)*comb(n,j) for j in range(n+1)),C(0))
    nd={}
    for r,val in d.items():
        row={}
        for mask in range(1<<n):
            a=mask
            for j,h in enumerate(r):
                if mask>>j&1:a|=h
            row[a]=row.get(a,C(0))+weights(mask.bit_count())/z
        assert sum(row.values(),C(0))==one
        for u,_,_ in children(r):
            a=u[-1]; m=sum(a>>j&1 and not any(a>>k&1 and h>>j&1 for k,h in enumerate(r)) for j in range(n))
            l=a.bit_count()-m
            assert row[a]*z==sum((comb(l,j)*weights(j+m) for j in range(l+1)),C(0))
            nd[u]=val*row[a]
    assert all(nd[u]==nd[v] for u in nd for v in neighbors(u))
    print('completion',n+1,len(nd),str(z))
    if n==5:
        r=(0,0,3,2,1)
        w=branch([Z,X,F(1,5)*(3*Z+4*X),F(1,5)*(3*Z-4*X)],psi)
        for vec in w.values():
            for x in vec.flat:
                assert sum((C(x)*nd[u] for u,_,_ in children(r)),C(0))==C(x)*d[r]
        print('unread sixth event verified',len(w))
    d=nd

