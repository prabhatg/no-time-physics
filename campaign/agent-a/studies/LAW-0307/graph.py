from source import Bus,log,np
from itertools import combinations,permutations
from math import factorial
def words(n,p=(),opens=(),m=0):
    if not opens and m==n:
        yield p
    if m<n:yield from words(n,p+(m,),opens+(m,),m+1)
    for j in opens:yield from words(n,p+(j,),tuple(k for k in opens if k!=j),m)
def cuts(w):
    a=0
    for j in w[:-1]:
        a^=1<<j
        yield a
def rank(rows):
    piv={}
    for r in rows:
        while r:
            j=r.bit_length()
            if j not in piv:piv[j]=r;break
            r^=piv[j]
    return len(piv)
def graph(n,w):
    adj=[0]*n
    for a in cuts(w):
        for j in range(n):
            if a>>j&1:adj[j]^=a^(1<<j)
    return adj
def field(n,w,x,L=3):
    K=(n+1)//2
    r=Bus(L,K);a=0;u=1
    for k,j in enumerate(w):
        if (x>>j&1)!=(a>>j&1):r.lap(1)
        a|=1<<j
        if k+1<len(w):u*=(-1j)**(r.field[0]**2)
    r.reset(n)
    return u
def test(n):
    reports={};nm=0
    for w in words(n):
        nm+=1
        a=graph(n,w);N=1<<n;amps=np.array([field(n,w,x) for x in range(N)])
        single=[amps[1<<j]/amps[0] for j in range(n)]
        for x in range(N):
            pred=amps[0]
            for j in range(n):
                if x>>j&1:pred*=single[j]*(-1)**((a[j]&x&((1<<j)-1)).bit_count())
            assert amps[x]==pred
        ent=[]
        for t in range(1,N//2):
            m=[j for j in range(n) if t>>j&1];b=[j for j in range(n) if not t>>j&1]
            M=amps.reshape([2]*n).transpose([n-1-j for j in m+b]).reshape(1<<len(m),-1)
            R=M@M.conj().T/N
            r=rank([a[j]&~t for j in m])
            assert abs(np.trace(R@R)-2.**(-r))<1.e-10
            ent.append(r)
        h=tuple(w[::-1].index(i) for i in range(n))
        spans=tuple(len(w)-1-h[i]-w.index(i) for i in range(n))
        label=''.join(map(str,w))
        val=reports.setdefault(spans,(label,a,ent))
        if val[2]!=ent and 'rival' not in reports:
            reports['rival']=(spans,val,(label,a,ent))
        log('word',n,label,*a,'cutRanks',*ent)
    print('total',n,nm,'rival',reports.get('rival'))
# Enumerate marked gaps by the span of their clique vectors, then close under labelling.
def catalog(n):
    edges=list(combinations(range(n),2));N=1<<len(edges)
    idx={p:i for i,p in enumerate(edges)}
    pp=np.array([[1<<idx[tuple(sorted((p[i],p[j])))] for i,j in edges] for p in permutations(range(n))],dtype=np.int64)
    def clique(s):
        return sum(1<<k for k,(i,j) in enumerate(edges) if s>>i&1 and s>>j&1)
    vectors=[clique(s) for s in range(1<<n)]
    seen=bytearray(N);left=N;classes=0
    for w in words(n):
        ways={0:0}
        for j,a in enumerate(cuts(w)):
            v=vectors[a]
            if v not in ways:ways.update({x^v:y+(1<<j) for x,y in ways.items()})
        for g,mask in ways.items():
            if seen[g]:continue
            classes+=1
            group=np.unique(pp@np.array([g>>i&1 for i in range(len(edges))]))
            for x in group:seen[x]=1
            left-=len(group)
            print('orbit',n,g,len(group),''.join(map(str,w)),mask)
        if not left:break
    print('catalog n classes labelled total missing first',n,classes,N-left,N,left,seen.index(0) if left else '-')
if __name__=='__main__':
    for n in range(1,6):test(n)
    for n in range(2,8):catalog(n)
