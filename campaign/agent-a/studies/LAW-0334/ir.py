"""LAW-0334 fresh massless SJ state-distance and six-probe test. See ir-plan.md."""
import band as b
from band import np,pi,norm,eigh,lstsq,sys

def host(D,N,n):
    # Real block Krylov on D. A random block and two reorthogonalizations per step.
    # Validate retained subspace against D, not merely its squared compression.
    L=int(np.sqrt(N/n));assert n*L*L==N;cut=n/(4*pi*16)
    if L<=2:return b.host(D,N,n)
    d=8 if L==4 else 16;limit=208*L
    Q=np.empty((N,limit),order='F')
    B=np.random.default_rng(843).normal(size=(N,d))
    Q[:,:d]=np.linalg.qr(B,mode='reduced')[0]
    H=np.zeros((limit,limit))
    for m in range(d,limit+1,d):
        V=Q[:,:m]
        X=D(Q[:,m-d:m])
        for _ in range(2):
            h=V.T@X; X-=V@h; H[:m,m-d:m]+=h
        H[m-d:m,:m-d]=-H[:m-d,m-d:m].T
        if m in [q*L for q in (168,184,208)]:
            J=H[:m,:m]
            J=(J-J.T)/2
            w,U=eigh(-J@J,driver='evd')
            ok=w>=(L*cut)**2
            A=U[:,ok]
            if norm(X@A[-d:])<1.e-8:
                W=V@A;s=np.sqrt(w[ok]); R=A.T@J@A
                assert len(s)%2==0 and np.max(abs(s[::2]-s[1::2]))<1e-6
                assert norm(W.T@W-np.eye(len(s)))<1.e-9
                # Check action in blocks to avoid dense host matrices.
                err=0
                for i in range(0,len(s),d):
                    err+=norm(D(W[:,i:i+d])-W@R[:,i:i+d])**2
                assert np.sqrt(err)<2.e-7
                return W[:n].copy(),s,R,L,cut
        if m<limit:Q[:,m:m+d]=np.linalg.qr(X,mode='reduced')[0]
    raise ArithmeticError('Block Krylov convergence')

def case(j):
    n=512
    # Same rejection generator as band.stratum, fresh seeds.
    def shell(s):
        k=n*(2*s-1)
        rg=np.random.default_rng([33442,j,s])
        pool=rg.uniform(-s,s,(8*k,2))
        return pool[np.max(abs(pool),axis=1)>s-1][:k]
    U=shell(1)[np.random.default_rng([33443,j]).permutation(n)]
    u,v=U.T
    t=(u+v)/2; x=(u-v)/2
    z=abs(t)+abs(x)<.8
    i,h=np.triu_indices(n,1)
    area=abs((u[i]-u[h])*(v[i]-v[h]))
    reference=-np.log(area)/(4*pi)+.125j*(np.sign(u[h]-u[i])+np.sign(v[h]-v[i]))
    def metric(W):
        w=W[i,h]
        c=(w-reference).real.mean()
        e=norm(w-reference-c)
        return [c,np.exp(-2*pi*c),e/norm(w),e/norm(w-w.real.mean()),e/np.sqrt(len(i))]
    def F(s):return (1-s*s)**3
    X=np.c_[t,t*x,(u**3+v**3)/2,(u**3-v**3)/2,F(u),F(v)]
    a=1-u*u;f=1-v*v
    Y=pi*np.c_[(a+f)/2,(u*a-v*f)/2,1.5*(a*u*u+f*v*v),1.5*(a*u*u-f*v*v),-6*u*F(u),-6*v*F(v)]
    def center(y):return y[z]-y[z].mean(0)
    T=center(Y)
    def rates(y):
        q=center(y)
        g=(q*T).sum(0)/(T*T).sum(0)
        return g,norm(q-T*g,axis=0)/norm(T,axis=0)
    assert norm(rates(Y+1)[0]-1)<1e-10
    rows=[]
    for L in range(2,9):
        U=np.vstack([U,shell(L)])
        if L not in (2,4,8):continue
        D=b.Query(U)
        V,s,J,side,cut=vals=host(D,len(U),n)
        for th in [1,1.4]:
            B,M,C,k=block=b.restrict(vals,th)
            W=V[:,-k:]@((np.diag(s[-k:])+1j*J[-k:,-k:])/2)@V[:,-k:].T
            W2=B@(C+.5j*M)@B.T
            P,G,_,_,_=b.algebra(block,0)
            raw=P@(G@(P.T@X))
            intercept=lstsq(np.c_[np.ones(z.sum()),x[z]**2,t[z]**2],raw[z,0],rcond=None)[0][0]/pi
            P,G,_,_,meta=b.algebra(block,1)
            obs=P@(G@(P.T@X))
            gain,res=rates(obs)
            # Exploratory transfer check requested after the six-probe protocol.
            Xq=t*t+x*x
            Yq=2*pi*t*(1-t*t-3*x*x)
            Tq=np.c_[Y[:,:2],Yq,Y[:,2]]
            Oq=np.c_[obs[:,:2],P@(G@(P.T@Xq)),obs[:,2]]
            loc=b.local(t[z],x[z],Oq[z],Tq[z])
            rows.append([j,L,th,*meta,*metric(W),*metric(W2),*gain,*res,rates(raw)[0][0],intercept,1/(gain[0]*L),intercept/L,*loc])
    return rows

if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as pool:
        result=pool.map(case,range(8))
    np.savetxt(sys.stdout,np.vstack(result),fmt='%.12g')
