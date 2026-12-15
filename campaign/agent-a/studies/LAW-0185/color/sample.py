from common import sample,diamonds,grid
from collections import Counter,defaultdict
import numpy as np
def paths(E,n):
    nxt=[[] for _ in range(n)]
    for u,v in E.tolist():nxt[u].append(v)
    reach=[None]*n
    mult=[0]*n
    out=np.zeros(4,dtype=int)
    for u in reversed(range(n)):
        dd={};seen=dup=0
        for v in nxt[u]:
            q=1<<v
            for length,m in reach[v].items():
                dd[length+1]=m|dd.get(length+1,0)
                q|=m
            dd[1]=(1<<v)|dd.get(1,0)
            dup|=mult[v]|(seen&q);seen|=q
        reach[u]=dd;mult[u]=dup
        distinct=first=0
        r=[0,0,0]
        for k,m in dd.items():
            distinct|=first&m;first|=m;r[k%3]|=m
        z=(r[0]&r[1])|(r[0]&r[2])|(r[1]&r[2])
        assert z&~distinct==distinct&~dup==0
        out+=[t.bit_count() for t in (first,dup,distinct,z)]
    return out
def peel(U,n):
    deg=np.bincount(U.ravel(),minlength=n)
    untouched=(deg==0).sum()
    ids=np.zeros(n,dtype=int)
    for col in U.T:np.bitwise_xor.at(ids,col,np.arange(len(U)))
    Q=list(np.flatnonzero(deg==1))
    rem=[]
    while Q:
        e=Q.pop()
        if deg[e]!=1:continue
        i=ids[e]
        rem.append(i)
        for j in U[i]:
            deg[j]-=1;ids[j]^=i
            if deg[j]==1:Q.append(j)
    return untouched,np.array(rem,dtype=int)
def disks(E,U):
    # U in removal order. Add faces to a disk in reverse elimination order.
    faces=[];points=[];idx=defaultdict(list)
    for i,row in enumerate(U.tolist()):
        face=set(row)
        assert len(face)==4
        faces.append(face)
        points.append(set().union(*(E[e] for e in row)))
        assert len(points[-1])==4
        for e in row:idx[e].append(i)
    ans=Counter()
    def grow(j,k,front,vertices):
        for a in sorted({a for e in front for a in idx[e] if a<j}):
            shared=front & faces[a]
            if len(shared)>2:continue
            s=set().union(*(E[e] for e in shared))
            if len(s)!=1+len(shared) or s!=points[a]&vertices:continue
            new=front^faces[a]
            ans[k+1,len(new)]+=1
            if k<3:grow(a,k+1,new,vertices|points[a])
    for i in range(len(U)):grow(i,1,faces[i],points[i])
    return [ans[j] for j in [(2,6),(3,6),(3,8),(4,8),(4,10)]]
def measure(label,d,n,rep,R):
    E,F,size=diamonds(R)
    z=paths(E,len(R))
    assert R.sum()==z[0]
    for smear in [0,1]:
        if smear:
            U=F;s=size
        else:
            U=F[size==2];s=size[size==2]
        untouched,p=peel(U,len(E))
        m=s[p]
        short=U[p[m==2]]
        disk=disks([set(t) for t in E.tolist()],short) if len(R)<=800 else [-1]*5
        print(label,d,n,rep,len(R),len(E),*z,smear,len(U),untouched,len(p),len(short),
              (m==3).sum(),(m==4).sum(),(m>=5).sum(),m.sum()-2*len(m),*disk,flush=True)
if __name__=='__main__':
    print('kind d nominal rep N E related multi unequal mod3 smear faces untouched peeled n2 n3 n4 n5plus sumExcess D26 D36 D38 D48 D410')
    for d in [2,4]:
        for m in ([9,16,25] if d==2 else [3,4,5]):
            measure('grid',d,m**d,0,grid(d,m)[1])
        for kind,NN,reps in [('poisson',[128,512],24),('fixed',[81,256,625],12)]:
            for n in NN:
                for r in range(reps):measure(kind,d,n,r,sample(d,n,r,kind)[1])
