"""Independent finite position-space and many-body test."""
import numpy as np
from scipy.linalg import schur
I=np.eye(2);X=np.array([[0.,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
N=4; V=N**3; J=np.eye(2*V)
xyz=np.indices((N,N,N)).reshape(3,-1)
src=[np.cos(np.pi*xyz[j]/2) for j in [1,2]]
def walk(A,h,e=0.):
    W=J
    R=np.eye(4*V)
    for j,s in enumerate([X,Y,Z]):
        T=np.roll(np.eye(V).reshape(N,N,N,V),1,axis=j).reshape(V,V)
        if j==0:T=T*np.exp(1j*A[:,None])
        S=np.kron(T,(I+s)/2)+np.kron(T.conj().T,(I-s)/2)
        if j==0:
            v=np.exp(-.5j*np.outer(h,[1,-1])).flatten()
            S=S*v[:,None]*v.conj()
        W=W@S
        if e:
            for t in [T,T.conj().T,-np.eye(V),-np.eye(V)]:
                H=np.kron(t,I)
                R=R@np.block([[np.cos(e)*J,-1j*np.sin(e)*H],[-1j*np.sin(e)*H.conj().T,np.cos(e)*J]])
    U=np.block([[.8*W,-.6j*J],[-.6j*J,.8*W.conj().T]])
    return R@U if e else U
S=np.kron([1,-1],(-1)**np.repeat(xyz[0],2))
zero=np.zeros(V)
def modes(U):
    D,B=schur(U,output='complex')
    E=-np.angle(np.diag(D))
    assert np.max(abs(U.conj().T@U-np.eye(len(U))))<1.e-9
    assert np.sum(E<0)==2*V and np.min(abs(E))>1e-6
    return E[E<0].sum(),B[:,E<0]
U=walk(zero,zero)
val,B=modes(U)
P=B@B.conj().T
assert np.max(abs(P+P*S[:,None]*S-np.eye(len(U))))<1e-9
def check(v,tag):
    D=U.conj().T@v
    assert np.max(abs(D-D*S[:,None]*S))<1e-9
    echo=np.linalg.det(B.conj().T@D@B)
    change,b=modes(v)
    n=np.linalg.norm((np.eye(len(U))-P)@v@B)**2
    assert abs(echo.imag)<1e-9 and abs(change-val)<1e-9
    assert np.max(abs(v+S[:,None]*v*S))<1e-9
    print(tag,'echo %.8f transitions %.8f'%(echo.real,n))
    return n
print('principal phase sum per site %.9f'%(val/V))
for i in [0,1]:
    def get(a,e=0,local=False):
        b=src[i] if not local else (np.arange(V)==0)
        return walk(a*b,zero,e) if not i else walk(zero,a*b,e)
    for a in [0,.03,-.03,.10,-.10]:
        n=check(get(a),str(i)+' '+str(a))
        if a:assert n>1e-5
    assert check(get(.1,local=True),'local')>1e-5
    eps=.1
    pulse=get(eps)
    series=[pulse,U,get(-eps,local=True),U]
    d=np.eye(len(U))
    for j in series:d=j@d
    d=np.linalg.matrix_power(U.conj().T,len(series))@d
    echo=np.linalg.det(B.conj().T@d@B)
    assert abs(echo.imag)<1e-9
    print('four-step echo %.9f'%echo.real)
    for e in [0.,.04,-.04,.08,-.08]:
        def f(t):return modes(get(t,e))[0]/V
        a0=f(0)
        def fd(t):return 2*(f(t)+f(-t)-2*a0)/t**2
        D=(4*fd(.0005)-fd(.001))/3
        data=np.loadtxt('loop.log',skiprows=1)
        val1=data[(data[:,0]==4)&(data[:,1]==e)&(data[:,2]==i)][0,5]
        print('direct vs Bloch',i,e,'%.6f'%val1,'residual <1e-5' if abs(D-val1)<1e-5 else D)
        assert abs(D-val1)<1e-5
