"""Gaussian reduction from the oriented ring-edge coordinates, charge-one units."""
import numpy as np
from scipy.special import exp1
from math import pi
np.set_printoptions(precision=9)
C4=np.array([[1,0,-1,0],[0,1,0,-1],[1,-1,1,-1]],float).T
C4=C4/np.linalg.norm(C4,axis=0)
C=np.kron(np.eye(3),C4)
lam=np.tile([2.,2.,4.],3)
I=np.eye(3)
def H(a):return a.conj().swapaxes(-1,-2)
def err(a):return np.max(np.abs(a))
def invsqrt(a):
    return np.divide(.5,np.sqrt(a.clip(0)),where=a>1e-9,out=np.zeros_like(a))
def independent(R):
    # Start over in four site coordinates on each ring, using a square root
    # of the kinetic matrix on the full unprojected space.
    b=np.kron(np.eye(3),np.roll(np.eye(4),-1,axis=0)-np.eye(4))
    ell=b.T@b
    Minv=2*ell
    d,U=np.linalg.eigh(Minv)
    S=(U*np.sqrt(d.clip(0)*(d>1e-9)))@U.T
    Sinv=np.linalg.pinv(S,rcond=1e-9)
    V=.5*b.T@(np.eye(12)-R@H(R)/4)@b
    e,u=np.linalg.eigh(S@V@S)
    qr=H(R)@b@S@u/4
    pr=H(R)@b@np.linalg.pinv(ell)@Sinv@u
    a=invsqrt(e)
    return (qr*a[...,None,:])@H(qr),(pr*(a*e)[...,None,:])@H(pr)
def block(k,check):
    z=np.exp(2j*pi*k)
    g=z-1
    R=np.zeros((len(k),12,3),complex)
    for d in range(3):
        i,j=(d+1)%3,(d+2)%3
        R[:,4*d,i]=1
        R[:,4*d+1,j]=z[:,i]
        R[:,4*d+2,i]=-z[:,j]
        R[:,4*d+3,j]=-1
    curl=R.reshape(-1,3,4,3).sum(axis=2)
    curl2=H(curl)@curl
    F=H(R)@C
    K=F@H(F)/4
    assert err(K-(I-curl2/16))<1e-12
    Omega2=(np.eye(9)-H(F)@F/4)*lam[None,None,:]*lam[None,:,None]
    w2,U=np.linalg.eigh(Omega2)
    zero=(k==0).all(axis=-1)
    assert w2.min()>-1e-9 and np.all((w2<1e-9).sum(axis=1)==1+2*zero)
    aa=(F*lam)@U*np.sqrt(2)/4
    pp=(F/lam)@U/np.sqrt(2)
    a=invsqrt(w2)
    Q=(aa*a[:,None,:])@H(aa)
    P=(pp*(a*w2)[:,None,:])@H(pp)
    Kp=(aa*(w2>1e-9)[:,None,:])@H(pp)
    # P has exact Gauss constraint and Kp agrees on physical currents.
    assert err(P@g[...,None])<1e-9
    assert err(curl@(Kp-K))<1e-9
    if check:
        iq,ip=independent(R)
        assert max(err(iq-Q),err(ip-P))<1e-9
    j=H(curl)[:,:,0:1]/2
    M=I+curl2/16
    def contract(X):return (H(j)@X@j)[:,0,0].real
    return np.array([P[:,0,0].real,(M@P@M)[:,0,0].real,contract(Q),
                     contract(P),contract(Kp),contract(I+0*Kp)])
def run(L):
    # plane normal x, rows grouped by transverse momenta
    c=np.indices((L,L)).reshape(2,-1).T
    out=sum(block(np.column_stack((np.full(len(c),i),c))/L,L==8) for i in range(L))/L
    out=out.reshape(6,L,L)
    def coarse(row):
        return row.reshape(2,L//2,2,L//2).mean(axis=(0,2))
    q,p,k,norm=map(coarse,out[2:])
    assert err(norm-1)<1e-12 and k.min()>.249999
    assert abs(k.mean()-9/16)<1e-12
    # Independent real-space restricted matrix assembly for the selected modes.
    if L==8:
        x=c[(c%2==0).all(axis=1)]
        W=np.exp(2j*pi*x@c.T/L)/L
        def mat(v):return ((W*v.ravel())@H(W)).real
        inv=np.linalg.inv(mat(out[4]))
        nu2=np.linalg.eigvalsh(mat(out[2])@inv@mat(out[3])@inv)
        assert err(nu2-np.sort((q*p/k**2).ravel()))<1e-9
    mu=np.sqrt(q*p)/k
    assert mu.min()>.5
    S=(mu+.5)*np.log(mu+.5)-(mu-.5)*np.log(mu-.5)
    print('L',L,'modes',mu.size,'minK %.9f maxK %.9f minNu %.9f maxNu %.9f'%(
        k.min(),k.max(),mu.min(),mu.max()))
    print('sumS %.9f nats/mode %.9f nats/site %.9f unitPshift %.9f'%(
        S.sum(),S.mean(),S.sum()/L**2,k.mean()))
    for index,row in enumerate(out[:2]):
        assert abs(row[0,0])<1e-12 and (row>1e-10).sum()==L**2-1
        lam=row[row>1e-10]
        print('normal' if index==0 else 'improved','mean %.9f'%(row.mean()))
        for N in (1,2,4,16,64):
            r=N*lam/(4*pi)
            D=np.exp(-r).sum()/L**2
            C=-.5*exp1(r).sum()/L**2
            D2=np.exp(-2*r).sum()/L**2
            assert abs(D-1)>.01 or abs(C+.5)>.005
            assert err(np.sqrt((q/N)*(p*N))/k-mu)<1e-12
            print('N %d D %.9f C %.9f W %.9f D2 %.9f'%(N,D,C,2+12*C,D2))
    return S.mean()
if __name__=='__main__':
    vals=[run(L) for L in [8,16,32,64]]
    print('entropy step within .001',abs(vals[-1]-vals[-2])<.001)
