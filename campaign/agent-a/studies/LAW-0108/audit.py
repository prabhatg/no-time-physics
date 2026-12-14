"""Independent partial transpose construction and large-guide verification."""
from score import *
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
def trial(U,c,a0):
    N=len(c)
    w=weight(c,a0)
    A=np.stack([U[x,y:y+N+1]*w[2*x+y,:,None] for x in range(2) for y in range(2)])/2
    r=A.reshape(4,-1)@A.reshape(4,-1).conj().T
    assert abs(r-reduce(gram(U,a0)[0],c,a0)).max()<1e-10
    P=r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    # rows ordered y,x. l runs 0 through N+1 with exterior zero amplitudes
    def rows(y,offset):
        return np.stack([np.pad(w[2*x],(offset,2-offset))[:,None]*
            np.roll(np.pad(U[x],((0,1),(0,0))),y,axis=0) for x in range(2)]).reshape(2,-1)/2
    A0,A1=rows(0,0),rows(1,2)
    B0,B1=rows(0,1),rows(1,1)
    full=np.vstack((B0,B1))
    Q=full@full.conj().T
    test=Q.copy()
    test[:2,:2]=A0@A0.conj().T
    test[2:,2:]=A1@A1.conj().T
    err=abs(test-P[np.ix_([0,2,1,3],[0,2,1,3])]).max()
    C,pas,act=bounds(c)
    sharp=np.maximum(c*c-np.r_[0,c[:-1]]*np.r_[c[1:],0],0).sum()/2
    n=neg(r)
    dist=sum(abs(np.linalg.eigvalsh(test-Q)))/2
    assert err<1e-9 and n<=dist+1e-9 and dist<=act+1e-9
    if not a0:assert n<=sharp+1e-9
    return [C,pas,sharp,act,dist,n,err]
def stress():
    rng=np.random.default_rng(108)
    f,put=save('stress','case shifted N C old positive general distance negativity reconstruction')
    for i in range(1024):
        N=int(rng.integers(2,25))
        c=rng.random(N)
        c/=np.linalg.norm(c)
        u=rng.normal(size=(2,N+2,4))+1j*rng.normal(size=(2,N+2,4))
        if i%4==0:u[0,:,:2]=0;u[1,:,2:]=0
        u/=np.linalg.norm(u,axis=2,keepdims=True)
        for a0 in (0,1):put([i,a0,N,*trial(u,c,a0)])
    for N in [3,257]:
        u=np.ones((2,N+2,1))
        u[1,1::2]=-1
        c=next(states(N))[1]*(1+.05*(-1.)**np.arange(N)) if N>3 else np.array([1.,0.,1.])
        c/=np.linalg.norm(c)
        ans=trial(u,c,0)
        print('parity',N,ans)
        put([-N,0,N,*ans])
    f.close()
def bench():
    # backward spatial ordering, factorized shell roots and Krylov/Taylor exponential
    f,put=save('independent','e b L x step halfcycles state_error mass_error')
    for e,b,L,N in cases:
        U=np.load('u%d_%d_%d.npy'%(round(e*1000),b,L))
        for x,k in [(1,0),(1,N//2+2),(0,-N//2+1)]:
            D,o=diag(e*x,b,L,k)
            def add(r,m,u):return r/2*(1-(np.sqrt(1-2*m/r)-u/r)**2)
            r=np.linspace(b,4,L+1)
            z=add(4,add(2,0,x*e),a)
            q=2*.1/(s(r,.85)+s(r,.95))
            M=add(b,add(r,z,q),B(b)+k*d)
            J=diags([o[::-1],M-M[-1],o[::-1]],[-1,0,1],format='csr')
            z0=np.zeros(L+1);z0[-1]=1
            P=expm_multiply((-1j*T/h)*J,z0,start=0,stop=1,num=3)
            for j in [1,2]:
                err=max(abs(P[j,::-1]*np.exp(-1j*M[-1]*T*j/(2*h))-U[x,k+N//2,j]))
                put([e,b,L,x,k,j,err,max(abs(M[::-1]-D))])
                assert err<1e-7,err
    f.close()
def summary():
    for nm in ['independent','scores','sectors','stress']:
        r=np.genfromtxt(nm+'.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
        if nm=='scores':
            good=(r['model']!='isolated')
            assert np.max(r['negativity'][good]-np.sqrt(np.maximum(0,1-r['C'][good]**2)))<1e-9
            print('original misses',sum(r['negativity']>r['bound']+1e-9))
        if nm=='sectors':
            print('energy norm',max(abs(r['mean_energy_error'])),max(abs(r['norm_error'])))
        if nm=='independent':print('propagation',max(r['state_error']),max(r['mass_error']))
        if nm=='stress':print('block reconstruction',max(r['reconstruction']))
if __name__=='__main__':stress();bench();summary()
