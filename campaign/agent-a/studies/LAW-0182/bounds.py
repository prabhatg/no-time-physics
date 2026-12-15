from score import *
from scipy.linalg import eigvalsh
def energy(W,q,m=.1):
    n=W-1
    J=np.eye(n,k=1)
    I=np.eye(n)
    B=np.kron((3+m-np.cos(q))*I-(J+J.T)*.5,np.eye(2))
    C=np.kron((J-J.T)/2j,np.array([[0,1],[1,0]]))+np.kron(I,np.sin(q)*np.array([[0,-1j],[1j,0]]))
    H=np.linalg.inv(B)
    Q=np.block([[H,-H@C],[-C@H,B+C@H@C]])
    return np.log(eigvalsh(Q,subset_by_index=(2*n,2*n))[0])
for W in [2,3,4,8,16,32,64,128]:
    M=energy(W,0)
    def c(q):return np.sqrt(energy(W,q)**2-M**2)/(2*np.arcsinh(np.sin(q/2)))
    print('W mass ratio q=pi/3,.004,.002',W,fmt([M,c(np.pi/3),c(.004),c(.002)]))
    if W==2:assert abs(M-np.log(2.1))<1e-12
# External-action response to sources and orthogonal modes
for root,W,L in [(Path(sys.argv[1]),2,6),(Path(sys.argv[1]),3,4),(Path(sys.argv[2]),2,6)]:
    A=[];X=[]
    for h in '01':
        tag=str(W)+str(L)+h+'1'
        U=np.fromfile(root/(tag+'.bin')).reshape(128,12,L,L,3*W-2)
        A.extend(U)
        X.extend(np.loadtxt(root/(tag+'.fields')))
    A=np.array(A)
    X=np.array(X)
    w=np.exp(X[:,2]-X[:,2].max())
    # curl_yz = dz at y+1 - dz - (dy at z+1 - dy)
    def cross(A):
        B=A[...,1:].reshape(*A.shape[:-1],W-1,3)
        curl=np.roll(B[...,1],-1,3)-B[...,1]-np.roll(B[...,0],-1,2)+B[...,0]
        e=np.sin(curl).mean(-1)
        o=np.sin(np.roll(A[...,0],-1,3)-A[...,0])
        return (e*o).mean((1,2,3))
    def reflect(A):
        # reflected axial links set to zero up to last by gauge restoration
        theta=A[...,0]
        z=np.stack([theta-np.roll(theta,-1,axis=i) for i in (3,2,1)],-1)
        B=A[...,1:].reshape(*theta.shape,W-1,3)
        return np.concatenate([-theta[...,None],(B[...,::-1,:]-z[...,None,:]).reshape(*theta.shape,-1)],-1)
    y=cross(A)
    assert max(abs(y+cross(reflect(A))))<1e-12
    assert abs(A-reflect(reflect(A))).max()<1e-11
    # reflection equivalent plaquette weights
    from wilson import invert
    for j in [0,128]:
        assert abs(invert(reflect(A[j:j+1])[0],W)[0]-X[j,2])<1e-7
    print('sym raw,err,paired',W,L,*jk(y[:,None],w,lambda v:v[0]),'0')
    for j in [3,10]:
        lo=lambda z:z[0]-z[-1]
        print('spectral lower,err',W,L,j,fmt(jk(X[:,j:j+7],w,lo)))
for m in ['.10652','.2','.23','.33']:
    U=np.vstack([np.loadtxt(Path(sys.argv[3])/('e'+h+m))[256:] for h in '01'])
    A=U[:,8:17].reshape(len(U),3,3).mean(1)
    print('bulk lower,err',m,fmt(jk(A,np.ones(len(A)),lo,32)))
