from network import *
from scipy.linalg import norm,svdvals
from numpy.linalg import inv
rng=np.random.default_rng(427)
def match(a,b,tol=1e-10):
    assert np.max(np.abs(a-b))<tol,(a,b)
def response(h,Lq,Kp,z,alpha,quad=False):
    n=len(h)
    a,b=Kp[:,0],Kp[:,-1]
    if quad:
        # Integrate each free delay separately. No access to internal amplitudes in the data.
        t,w=np.polynomial.legendre.leggauss(96)
        G=-16j*sum(y*np.exp(16j*z*(x+1))*go(h,16*(x+1)) for x,y in zip(t,w))
        match(G,inv(z*np.eye(n)-h),1e-12)
    else:
        G=inv(z*np.eye(n)-h)
    C=[np.eye(n)+v*np.outer(q,q.conj()) for v,q in zip(alpha,Lq.T)]
    def port(*ops):
        x=G@a
        for c in ops:x=G@c@x
        return b.conj()@x
    eye=np.eye(n)
    s=np.array([port(c)-port(eye) for c in C])
    D=np.array([[port(d,c)-port(d,eye)-port(eye,c)+port(eye,eye) for d in C] for c in C])
    out=port()-s@np.linalg.solve(D,s)
    actual=inv(z*np.eye(Kp.shape[1])-Kp.conj().T@h@Kp)[-1,0]
    match(out,actual)
    return out,port(),s,D
def phase(t):
    H=system(1).astype(complex)
    H[5,4]=np.exp(1j*t)
    H[4,5]=np.exp(-1j*t)
    return H
p0=abs(word(phase(np.pi),times,[kick(0),kick(1)]))**2
p1=abs(word(phase(0),times,[kick(0),kick(1)]))**2
for t in np.linspace(0,2*np.pi,81):
    H=phase(t)
    residual=abs((K.T@H@K)[2,1])**2
    p=abs(word(H,times,[kick(0),kick(1)]))**2
    match((p-p0)/(p1-p0),residual)
    match(residual,np.cos(t/2)**2)
print('81 phases, squared residual coupling from two flip probability')
for sign in [1,-1]:
    H=system(sign)
    out,raw,s,D=response(H,J,K,1j,[-2,-2],True)
    std=svdvals(D)[-1]
    print('sign %d raw %.10f deleted %.10f sigma_min %.10f norm_s %.10f'%(sign,raw.real,abs(out),std,norm(s)))
    match(s.real,0);match(D.imag,0); print('single imag',np.round(s.imag,8),'double real',np.round(D.real,8).tolist())
    for eps in [1e-5,.0001,.001]:
        assert eps<std
        err=eps+(2*norm(s)*eps+eps**2)/(std-eps)+norm(s)**2*eps/(std*(std-eps))
        print('eps %.7f radius %.10f'%(eps,err))
    for z in [1j,.6+.8j,-.7+1.1j]:
        response(H,J,K,z,np.exp(1j*np.array([.71,-1.1]))-1)
for r in range(1,6):
    for i in range(40):
        n=r+4
        m=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        h=(m+m.conj().T)/np.sqrt(n)
        j=np.eye(n)[:,4:]
        k=np.eye(n)[:,:4]
        response(h,j,k,rng.uniform(-2,2)+1j,np.exp(1j*rng.uniform(.3,4,r))-1)
print('200 complex Hermitian networks, 1 to 5 monitored modes, unequal kicks')
