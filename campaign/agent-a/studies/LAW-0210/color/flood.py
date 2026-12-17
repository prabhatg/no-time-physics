import numpy as np
from csv import DictReader
from common import intervals
from sprinkle import paired
old={}
for row in open('sources.log'):
    w=row.split()
    if w[0].isdigit():old[int(w[0]),int(w[1])]=int(w[3])
def verify(p,r):
    # Rounding to nearest multiple of 2^-24. Each difference err <= 1 in integer scale.
    q=np.rint(p*2**24).astype('int64')
    assert (abs(q)<2**26).all()
    for l in range(0,len(p),128):
        idx=slice(l,l+128)
        u=q[None,:,:]-q[idx,None,:]
        t=u[:,:,0]
        z=2*t*t-(u*u).sum(2)
        err=(2*abs(u)+1).sum(2)
        fixed=(abs(z)>err)
        assert np.array_equal(r[idx][fixed], ((t>0)&(z>0))[fixed])
        for i,j in np.argwhere(~fixed):
            i+=l
            if i>=j:continue
            pair=[float(x).as_integer_ratio() for point in (p[i],p[j]) for x in point]
            m=max(y for x,y in pair)
            a=[x*(m//y) for x,y in pair]
            d=[a[k+4]-a[k] for k in range(4)]
            assert (d[0]>0 and d[0]**2>sum(x*x for x in d[1:]))==bool(r[i,j])
    assert np.all(np.diff(p[:,0])>=0) and not np.tril(r).any()
def run(L,h,rev):
    # Cover input wire delivers payload (length, trit) or blank.
    # Printed paths are only an external audit trace, not a packet field.
    boxes=[[] for _ in L];routes={};nt=0
    for i in range(len(L)):
        if i==0:prefix=(0,);label=0
        else:
            b=boxes[i][::-1] if rev else boxes[i]
            if not b:continue
            if len(b)>=6:routes[i]=[u[2] for u in b[:6]]
            size,label,prefix=min(b,key=lambda u:u[0])
            if size>=h:continue
        for j in np.flatnonzero(L[i]):
            j=int(j)
            boxes[j].append((len(prefix),(label+(i+1)*j)%3,prefix+(j,)))
            nt+=1
    for t,P in routes.items():
        assert len({p[-2] for p in P})==6
        assert all(p[0]==0 and p[-1]==t and len(p)<=h+1 and all(L[x,y] for x,y in zip(p,p[1:])) for p in P)
    return routes,nt
print('n seed events oldMax oldSinks newSinks activePackets allCovers witness')
stats=[]
for row in DictReader(open('panel.csv')):
    if row['d']!='4' or row['mode']!='poisson':continue
    n,r=int(row['n']),int(row['r'])
    P,R,g,_=paired(4,n,r)
    assert len(P)==int(row['N']) and [sum(g==j) for j in range(6)]==[int(row['h'+j]) for j in 'ASMCEH']
    verify(P,R)
    L=R&(intervals(R)==0)
    k=L[0].astype(int)@L
    A,_=run(L,2,False)
    assert len(A)==old[n,r] and set(A)==set(np.flatnonzero(k>=6))
    B,c=run(L,3,False)
    D,d=run(L,3,True)
    assert B.keys()==D.keys() and c==d
    check=((L[0]|(k>=1)).astype(int)@L)>=6
    assert set(B)==set(np.flatnonzero(check))
    wit='/'.join('.'.join(map(str,p)) for p in B[min(B)]) if B else '-'
    print(n,r,len(P),int(k.max()),len(A),len(B),c,L.sum(),wit)
    if r:stats.append((len(A)>0,len(B)>0,len(B)==1,c,L.sum()))
v=np.array(stats)
print('held',len(v),'totals',*v.sum(0),'peak',*v.max(0))
