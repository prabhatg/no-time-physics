"""Additional challenge. Temporal Fourier blocks of four-component Wilson matrix."""
from fermion import modes, curvature, np, nt, m, pi, s1, s2, s3
def full(L,W,q):
    n=W-1
    S=np.roll(np.eye(L),-1,axis=1)
    D=np.eye(n,k=1)
    I=np.eye(L*n)
    small=np.eye(2)
    X,Y=np.kron(np.eye(L),D),np.kron(S,np.eye(n))
    H=np.sqrt(2/W)*np.sin(pi*np.arange(1,W)/W)
    y=np.arange(L)*2*pi/L
    h=np.kron((np.sqrt(2) if q else 1)*np.cos(y*q),H)
    sp=np.kron(s1,X-X.T)/2+np.kron(s2,Y-Y.T)/2
    def p(t):
        data=[]
        for kz in y:
            B=np.kron(small,(4+m-np.cos(kz))*I-.5*(X+X.T+Y+Y.T))
            C=sp+1j*np.sin(kz)*np.kron(s3,I)
            for kt in (2*np.arange(nt)+1)*pi/nt:
                Z=np.diag(np.tile(np.exp(1j*kt+t*h),2))
                data.append(np.block([[B-np.diag(1/np.diag(Z)),C],[C,B-Z]]))
        return np.linalg.slogdet(np.stack(data))[1].sum()/(nt*L**2)
    dt=.001
    return (p(dt)+p(-dt)-2*p(0))/dt**2
for W in (2,3,4):
    e,U,Q=modes(W,4)
    for q in (0,1):
        h=np.tile(np.sqrt(2/W)*np.sin(pi*np.arange(1,W)/W),4)
        a,b=curvature(e,U,h,q)
        err=abs(full(4,W,q)-a)
        print('W q',W,q,'direct Wilson temporal-source check error < 1e-6',bool(err<1e-6))
        assert err<1e-6
