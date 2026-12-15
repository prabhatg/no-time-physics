from su import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from collections import Counter

def ward(E,S,U,n):
    i,j,k,l=S.T
    L=[U[i],U[j],inv(U[l]),inv(U[k])]
    W=[mul(mul(L[r],L[(r+1)%4]),mul(L[(r+2)%4],L[(r+3)%4])) for r in range(4)]
    J=np.zeros_like(U)
    for e,r,sign in [(i,0,-1),(j,1,-1),(l,3,1),(k,0,1)]:
        np.add.at(J[:,1:],e,sign*B*W[r][:,1:])
    D=np.zeros((n,4))
    np.add.at(D,E[:,0],J)
    np.add.at(D,E[:,1],-mul(mul(inv(U),J),U))
    scale=np.arange(3*len(E)).reshape(-1,3)
    T=np.cos(scale);mod=np.linalg.norm(T,axis=1)
    T=T/mod[:,None]
    def evaluate(t):
        V=mul(np.column_stack([np.full(len(U),np.cos(t)),np.sin(t)*T]),U)
        return B*loops(V,S)[:,0]
    delta=(evaluate(1.e-5)-evaluate(-1.e-5)).sum()/2.e-5
    err=abs((T*J[:,1:]).sum()-delta)
    assert err<1.e-6 and np.max(abs(D))<1.e-8
    return np.max(abs(D)),err

def reduceword(w):
    out=[]
    for j in w:
        if out and out[-1]==-j:out.pop()
        else:out.append(j)
    return out
def inverse(w):return [-t for t in w[::-1]]
def testword(w,sel):
    # Integrate unique letters, commute the scalar result and freely reduce.
    cost=0
    while w:
        counts=Counter(map(abs,w))
        lone={j for j,f in counts.items() if f==1}
        if not lone:return None
        assert all(sel[j-1] for j in lone)
        cost+=len(lone)
        w=reduceword(j for j in w if abs(j) not in lone)
        while len(w)>=2 and w[0]==-w[-1]:w=w[1:-1]
    return cost
def run(d,n,r):
    X,R=get(d,n,r)
    E,F,size,sel,_,S,H=build(R,np.random.default_rng([1885,d,n,r]))
    U=evolve(S,H);err,der=ward(E,S,U,n)
    root=np.ones(len(E),bool);root[S[:,1]]=False
    def cc(A):
        return connected_components(csr_matrix((np.ones(len(A)),tuple(A.T)),shape=(n,n)),directed=False,return_labels=False)
    c=cc(E)
    assert c==cc(E[root])
    bits=[1<<i for i in range(len(E))]
    latent=sum(bit for bit,m in zip(bits,root) if m)
    byhead=[0]*n
    word=[[j+1] for j in range(len(E))]
    for i,j,k,l in S.tolist():
        byhead[E[j,1]]|=1<<j
        bits[j]^=bits[i]^bits[k]^bits[l]
        word[j]=reduceword(inverse(word[i])+word[k]+word[l]+word[j])
    past=[sum(byhead[i] for i in np.where(R[:,j])[0]) for j in range(n)]
    x=E[F[:,0],0];y=E[F[:,1],1]
    lengths=np.array(list(map(int.bit_count,past)))
    total=len(S)*len(F);later=lengths[y].sum();inside=lengths[x].sum()
    remote=total-later-sum(byhead[t].bit_count() for t in y)
    roots=0;unknown=0;results=np.zeros((2,4));high=0;minresp=1.
    for m,(i,j,k,l) in enumerate(F.tolist()):
        dep=bits[i]^bits[j]^bits[k]^bits[l]
        if sel[m]:assert dep==1<<j
        u=dep&~latent
        assert not (u&~(past[y[m]]|byhead[y[m]]))
        A=(u&past[y[m]]).bit_count();B0=(u&past[x[m]]).bit_count()
        if dep&latent:
            roots+=1
            results[:,1]+=(A,B0)
            continue
        if not A:continue
        w=reduceword(word[i]+word[j]+inverse(word[l])+inverse(word[k]))
        cost=testword(w,~root)
        if cost is None:
            unknown+=1
            results[:,2]+=(A,B0)
        else:
            assert cost>=1
            high=max(high,cost)
            minresp=min(minresp,2*a**cost)
            results[:,0]+=(A,B0)
            results[:,3]+=2*a**cost*np.array([A,B0])
    return [len(E)-n+c,len(E)-n+c-len(S),c,len(F)-roots,unknown,
            remote,later,inside,*results.ravel(),high,minresp if high else 0.,err,der]
if __name__=='__main__':
    print('d n r cycle flat components rootEven unknown remote later inside certified rootOdd missing signal certifiedI rootOddI missingI signalI high minSignal ward derivative')
    for d in [2,4]:
        for n in [128,256,512]:
            for r in range(12):print(d,n,r,*['%.10g'%s for s in run(d,n,r)],flush=True)
