from charged import *
from scipy.sparse import csr_matrix
def gap(n):
    a=np.arange(1<<n,dtype=np.int32)
    masks=a[np.bitwise_count(a)==n//2];d=len(masks)
    index=np.zeros(len(a),dtype=np.int32);index[masks]=np.arange(d)
    flux=np.zeros(d);V=flux.copy();T=csr_matrix((d,d))
    h=np.sqrt(2)/n
    for i in range(n-1):
        b=(masks>>i)&3
        flux+=(b&1)-i%2
        V+=(flux-.25*(-1)**i)**2
        I=np.flatnonzero(b==1);J=index[masks[I]^(3<<i)]
        T+=csr_matrix((np.full(len(I),-.5/h),(I,J)),shape=(d,d))
    H=T+T.T+diags(h*V/2)
    y,x=eigsh(H,k=2,which='SA',tol=1e-10,v0=np.random.default_rng(325800+n).normal(size=d))
    assert np.linalg.norm(H@x-x*y)<1e-6
    return (y[1]-y[0])**2-(2*np.sin(pi/(2*(n+1)))/h)**2
def color(n):
    H,V,C,_=setup(n,np.ones(n-1))
    y,x=eigsh(H+V,k=14,which='SA',tol=1e-11,v0=np.random.default_rng(n).normal(size=H.shape[0]))
    q=x[:,0];z=2*(V@q-(q@(V@q))*q)
    e=y[1:]-y[0]
    f=np.abs(x[:,1:].T@z)**2
    W=f*e*.9**2*np.sinc(e*.9/(2*pi))**2
    print('color site level gap variance fraction work casimir')
    for i,u in enumerate(e):
        if i==0 or f[i]>1e-7:
            b=x[:,i+1]
            print(n,i+1,fmt(u,f[i]/(z@z),W[i],b@(C@b)))
if __name__=='__main__':
    for n in [6,8]:color(n)
    A=[]
    for n in (14,16,18,20,22):
        y=gap(n);A.append(y)
        print(n,'m² deviation',fmt(y,pi*y-1),flush=True)
    for j in (0,1):
        p=np.polyfit(1/np.arange(14+2*j,22+2*j,2),A[j:j+4],1)[1]
        print('intercept relative',fmt(p,pi*p-1))
