"""Dual on one field only. Verify exactly using Laurent transports bounded by rational intervals."""
from verify import *
def dressedonly(n,k):
    X,r,T,rows=history(n,k)
    tab=table(X,r,rows)
    b,d,c=dualread(n,k,'field')
    B,H=np.array(b,object);D,J=np.array(d,object)
    assert B.shape==(2*len(rows),D.shape[0]) and D.shape[1]==2*n
    assert np.shape(c)==(len(rows),2,4,5) and B.shape==H.shape and D.shape==J.shape
    assert norm(b)*norm(d)<2**124 # Cauchy, absolute partial sums below 2^62
    B,H,D,J=map(lambda z:z.astype(np.int64),(B,H,D,J))
    val=err=0
    for i,(j,a,M) in enumerate(rows):
        e=(a[:,None]*2+np.arange(2)).ravel()
        U,V=B[2*i:2*i+2],H[2*i:2*i+2]
        W,Z=D[:,e],J[:,e]
        def prod(X,Y):return X@Y
        R=(prod(U,W)-prod(V,Z)).reshape(2,-1,2).transpose(0,2,1).reshape(4,-1).tolist()
        I=(prod(U,Z)+prod(V,W)).reshape(2,-1,2).transpose(0,2,1).reshape(4,-1).tolist()
        A,E=np.array(c[i],object)
        val+=sum((A*T[0]+E*T[1]).ravel())
        C,G=(A@M.T).tolist(),(E@M.T).tolist()
        for l,q in enumerate(a):
            u,v,w,x=tab[q,j]
            bot=max(0,u,-v)**2+max(0,w,-x)**2
            assert bot>0
            for p in range(4):
                t=int(R[p][l]); y=int(I[p][l])
                lo,hi,ld,hd=times((t,t,y,y),(u,v,-x,-w))
                g=S*C[p][l];h=S*G[p][l]
                sq=max((lo-g)**2,(hi-g)**2)+max((ld-h)**2,(hd-h)**2)
                err+=(sq+bot-1)//bot
    gap=2*val-norm(b)-norm(d)
    print('dressed exclusion',n,k,len(rows),gap,8*len(rows)*err,flush=True)
    assert gap>0 and gap**2>8*len(rows)*err
if __name__=='__main__':
    for row in sys.argv[1:]:dressedonly(*map(int,row.split(',')))
