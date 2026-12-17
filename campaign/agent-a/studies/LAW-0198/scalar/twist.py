from verify import *
from scipy.sparse import eye
from flint import arb as A,ctx
ctx.prec=144
def kernel(P):
    # images of signed-permutation projectors (I±R)(I±T²).
    B=P.tocsc()
    I=[];J=[];V=[];seen=set();c=0
    for j in range(B.shape[1]):
        if j in seen:continue
        sl=slice(*B.indptr[j:j+2])
        if sl.start==sl.stop:continue
        rows=B.indices[sl];data=B.data[sl]
        assert np.all(abs(data)==abs(data[0]))
        assert seen.isdisjoint(rows)
        I.extend(rows);J.extend([c]*len(rows));V.extend(np.sign(data))
        seen.update(rows)
        c+=1
    return coo_matrix((V,(I,J)),shape=(P.shape[0],c),dtype=np.int64).tocsr()
def level(a,b,sea,d):
    hop,f,g,j,T,R=graph(a,b,sea,True)
    H=hop+diags(f*d+g*unit+j*(unit//8),dtype=np.int64)
    I=eye(H.shape[0],dtype=np.int64,format='csr')
    assert (H@T!=T@H).nnz==0 and (H@R!=R@H).nnz==0
    assert (R@T@R!=T.T).nnz==0 and (T@T@T@T!=(-1)**(a+b)*I).nnz==0
    charge=a+b
    Q=kernel((I+R)@(I if charge==1 else I+(-1 if charge else 1)*T@T))
    W=(Q.T@Q).diagonal()
    Hsmall=Q.T@H@Q
    assert len(W)>1
    N=diags(W**(-.5))
    ref=round(eigsh(N@Hsmall@N,k=1,which='SA',v0=np.random.default_rng(199).normal(size=len(W)),tol=1e-13)[0][0])
    def project(x,ref):
        # integer linear combination plus sqrt(2) in the one-charge sector
        if charge==2:return
        y=(T+T.T)@x if charge==1 else T@x
        def form(u,v):return sum(int(i)*int(j) for i,j in zip(u,H@v-(ref+5)*v))
        m=A(2).sqrt() if charge==1 else A(1)
        assert m*m*form(x,x)+2*m*form(x,y)+form(y,y)<0
    inertia(H,Q,ref,True,project)
    if charge==0:
        for B in ((I+R)@(I-T@T),(I-R)@(I+T@T)):
            Q=kernel(B)
            if Q.shape[1]>0:inertia(H,Q,ref,False)
    return ref
print('sea V C E B2lo B2hi (all ticks 1e-7)')
for line in open('verified.log').readlines()[1:]:
    sea,h,t,d,v,c,e,w,g,f,_=map(int,line.split())
    if t!=6250000 or h!=2:continue
    V,C,E=[level(a,b,sea,d) for a,b in [(0,0),(1,0),(1,1)]]
    assert V+5<c-5
    for a in range(1,5):
        for b in range(a+1):assert minimum(sector(a,b,sea,h,d,t)[0],None)>V+5
    B=2*C-E-V
    A0=2*c-e-v;A2=c+g-f-v
    assert B>20 and 10*(B+20)<9*(A2-20)
    assert (B+20<A0-20 if sea==0 else B-20>A0+20)
    print(sea,V,C,E,B-20,B+20,flush=True)
    p,q,r,s=(11358,11360,7127,7128) if sea else (9464,9466,6531,6532)
    assert p*(A0+20)<10000*(B-20)<10000*(B+20)<q*(A0-20)
    assert r*(A2+20)<10000*(B-20)<10000*(B+20)<s*(A2-20)
