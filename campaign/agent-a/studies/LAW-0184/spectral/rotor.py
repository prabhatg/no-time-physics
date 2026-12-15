import numpy as np
from scipy.linalg import svd,eigh
coef=np.loadtxt('bounds.txt')
def calc(x,Q,N):
    a=8*np.arcsinh(x/2)
    n=np.arange(-N,N+1)+Q//2
    # W(delta) square root of spatial weight, up to normalization.
    R=np.exp(-a*abs(n[:,None]-n))
    d=np.exp(-.5*a*(abs(n)+abs(Q-n)))
    b,s,_=svd(R*d,lapack_driver='gesvd')
    assert min(s)>0
    E=-2*np.log(s/max(s))
    p=np.exp(-24*E);p/=sum(p)
    # S raises n by 1
    S=np.diag(np.ones(len(E)-1),-1)
    U=(S-S.T)/(2j)
    g=b.T@U@b
    i,j=np.triu_indices(len(n),1)
    z=E[j]-E[i]
    c=(p[i]+p[j])*abs(g[i,j])**2
    val=np.exp(-np.outer(np.arange(13),z))
    K=(val+np.exp(-np.outer(24-np.arange(13),z)))/(1+np.exp(-24*z))
    moments=K@c
    r=c*np.tanh(12*z)
    expected=[r@((z*np.cos(z)+np.sin(z)/2)/(z*z+.25)),2*r@np.sin(z)]
    for k in range(2):
        lo,hi=coef[2*k:2*k+2]@moments
        assert lo<=expected[k]<=hi
    # Real-time computation in the truncated rotor basis, independent of response envelopes.
    # impulse via finite rotations. Filter via Liouville resolvent in kinetic evolution.
    H=(b*E)@b.T
    rho=(b*p)@b.T
    h,A=eigh(H)
    P=(A*np.exp(-1j*h))@A.T
    V=P.conj().T@U@P
    u,v=eigh(U)
    def read(f):
        B=(v*np.exp(1j*f*u))@v.conj().T
        return np.trace(V@B@rho@B.conj().T).real
    eps=1e-5
    impulse=(read(eps)-read(-eps))/(2*eps)
    # (1/2+i[H,.])Y=(i/2)[U,rho] is the linearized state at switch-off.
    D=.5j*(U@rho-rho@U)
    Y=A@((A.T@D@A)/(.5+1j*(h[:,None]-h)))@A.T
    assert abs(.5*Y+1j*(H@Y-Y@H)-D).max()<1e-9
    f=np.trace(V@Y).real
    err=max(abs(f-expected[0]),abs(impulse-expected[1]))
    assert err<1e-7
    return np.r_[E[1],moments[:2],f,impulse,coef@moments]
print('x Q N gap C0 C1 filtered impulse filter-lo hi impulse-lo hi')
for x in [.0668,.10652]:
    for Q in [0,2,5,10,20]:
        runs=[]
        for N in [16,32,48,64]:
            row=calc(x,Q,N)
            runs.append(row)
            print(x,Q,N,*('%.8f'%v for v in row))
        print('last discrepancy %.6g'%max(abs(runs[-1]-runs[-2])))
