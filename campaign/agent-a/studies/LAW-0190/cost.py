"""Size-uniform necessary conditions and independent finite integrals."""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
import bubble as b
def cell(N,a,lam):
    # Single corner, H chosen so m^4 G^2=a. Exact effective determinant 1-au.
    # Set m^4/g=a+.04. Keep lambda >= a^2. Integrate after u=y/sqrt(N).
    f=lambda u:-np.log1p(-u)-u
    def w(y):
        u=y/np.sqrt(N)
        if u>=1:return 0
        return np.exp(-N*(.04*u+lam*f(u)-f(a*u)))
    def D(y):
        u=y/np.sqrt(N)
        return N*(.04*u+lam*u*u/(1-u)-(a*u)**2/(1-a*u))
    def I(g):
        return quad(lambda x:g(x)*w(x),0,np.sqrt(N),epsabs=1e-12)[0]
    z=I(lambda x:1)
    ratio=I(D)/z
    assert abs(ratio-1)<1e-8
    return I(lambda x:x)/z*np.sqrt(N),abs(ratio-1)
def finite():
    for N in (2,8,128,2048):
        for lam in (1,.25):
            print('N',N,'barrier',lam,'<Nu> %.8f radial error %.3g'%cell(N,.5,lam))
    rng=np.random.default_rng(190)
    # Exact coarse random transport matrix with correct flat symbol, used as a domination rival.
    # Entries sum over equivalent signed displacements on a 2^4 torus.
    T=np.array([[2.,1.],[1.,2.]])/3
    A=1.5*np.kron(np.kron(T,T),np.kron(T,T))
    I=np.eye(16)
    for m in (.2,.5):
        G=np.linalg.inv((m*m+1.5)*I-A)
        B=np.trace(G@G)/16
        a2=m**8*np.trace(np.linalg.matrix_power(G,4))/16
        print('box m',m,'B0 %.8f a2 %.8f'%(B,a2))
        for run in range(3):
            worst=np.zeros(4)
            for _ in range(16):
                t=rng.uniform(-np.pi,np.pi,(16,16))
                P=A if run==0 else A*np.exp(1j*(t-t.T))
                H=(m*m+1.5)*I-P
                g=np.linalg.inv(H)
                assert (abs(g)-G).max()<1e-10
                s=m*m*rng.uniform(.1,.99,16)*np.exp(1j*rng.uniform(0,2*np.pi,16))
                if run==2:s[:]=.75*m*m
                X=g@np.diag(s)@g@np.diag(s.conj())
                u=(abs(s)/m**2)**2
                for j in range(1,5):
                    R=np.trace(np.linalg.matrix_power(X,j)).real/((m**4*B if j==1 else a2)*(u**j).sum())
                    assert 0<=R<=1+1e-9
                    worst[j-1]=max(worst[j-1],R)
            print('  phase',run,'ratios',' '.join('%.7f'%v for v in worst))
def moment(n,m):
    # independent 4D transform y=pi*t^2
    x,w=roots_legendre(n)
    t=.5*(1+x)
    w=t*w
    p=(2+np.cos(np.pi*t*t))/3
    D=np.multiply.outer(np.multiply.outer(p,p),p)
    W=np.multiply.outer(np.multiply.outer(w,w),w)
    m2=m*m
    I=np.zeros(2)
    for a,bw in zip(p,w):
        y=1/(m2+1.5*(1-a*D))**2
        I+=bw*np.array([np.sum(W*y),m**8*np.sum(W*y*y)])
    return I
if __name__=='__main__':
    finite()
    b.setup(48)
    print('m B0 a2 supportN radialN lambdaSoft=2*a2 radialSoft ratN32')
    for m in b.masses:
        B=b.bubble(b.pair(m,0,1),0)
        g=1/(B+b.kap)
        a=moment(40,m)
        z=moment(56,m)
        assert abs(z[0]-B)<5e-7
        assert abs(a[1]/z[1]-1)<1e-4
        a2=z[1]
        c=.9*g
        floor=lambda lam:(lam-a2)*c*c/(m**8*(1-b.kap*c))
        print(m,'%.10f %.8g %.6g %.6g %.6g %.6g %.6g'%(B,a2,c/m**4,floor(1),2*a2,floor(2*a2),m**4*np.sqrt(32/(1-a2))/g))
