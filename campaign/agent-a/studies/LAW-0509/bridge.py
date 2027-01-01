"""Haar to h=1 to massless D-source bridge, small periodic tori."""
import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
import numpy as np
pauli=[np.array(a,complex) for a in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
g=[np.kron(pauli[0],a) for a in pauli]+[np.kron(pauli[1],np.eye(2))]
def setup(shape):
    global n,s,fwd,G,x
    n=np.prod(shape)
    s=np.arange(n)
    x=np.array(np.unravel_index(s,shape)).T
    fwd=np.array([np.roll(s.reshape(shape),-1,j).ravel() for j in range(4)])
    G=np.tile([-1.,-1.,1.,1.],n)
def Hmat(U):
    A=np.zeros((n,4,n,4),complex)
    for j,t in enumerate(fwd):
        A[s,:,t,:]-=U[:,j,None,None]*(np.eye(4)-g[j])/2
        A[t,:,s,:]-=U[:,j,None,None].conj()*(np.eye(4)+g[j])/2
    return G[:,None]*(A.reshape(4*n,4*n)+3*np.eye(4*n))
def flux(shape):
    setup(shape)
    A=np.zeros((n,4))
    for a,b in ((0,1),(2,3)):
        A[:,a+1]=x[:,a]*2*np.pi/(shape[a]*shape[a+1])
        A[:,a]=-np.where(x[:,a]==shape[a]-1,x[:,a+1],0)*np.pi*2/shape[a+1]
    return A
from scipy.linalg import eigh,svd
def links(U):
    line=U[:,3]
    side=U[:,0]*U[fwd[0],3]*U[fwd[3],0].conj()
    P=np.array([(U[:,i]*U[fwd[i],j]*(U[fwd[j],i]*U[:,j]).conj()).real
                  for i in range(4) for j in range(i)])
    return line, side, P.sum()
def evaluate(U,check=False):
    H=Hmat(U)
    assert abs(H-H.T.conj()).max()<1e-12
    E,Y=eigh(H,driver='evd')
    gap=abs(E).min()
    assert gap>1e-7
    idx=int((E<0).sum()-2*n)
    Q=(G[:,None]*Y*np.sign(E))@Y.T.conj()
    I=np.eye(4*n)
    D=I+Q
    Dh=I+D/2
    logR=np.log(abs(E)).sum()
    logh=np.linalg.slogdet(Dh)[1]
    if idx==0:
        sign,log0=np.linalg.slogdet(D)
        assert abs(sign-1)<1e-8
        r=np.exp(log0-logh)
        t=0.
        J=r*np.linalg.inv(D)
        assert np.abs(J+G[:,None]*J*G-r*I).max()<1e-10
    else:
        Y0,S,V=svd(D)
        assert (S<1e-9).sum()==abs(idx) and S[-1-abs(idx)]>1e-6
        r=0.
        t=0.
        J=0*Q
        if abs(idx)==1:
            t=np.exp(np.log(S[:-1]).sum()-logh)
            J=t*np.outer(V[-1].conj(),V[-1])
            assert np.abs(J-G[:,None]*J*G).max()<1e-10
    if check:
        assert np.linalg.norm(J,ord=2)<=1+1e-10
        m=1e-6
        Dm=D+m*(I-Q)/2
        Jm=np.linalg.inv(Dm)*np.exp(np.linalg.slogdet(Dm)[1]-logh)
        assert abs(Jm-J).max()<1e-5
    A=J.reshape(n,4,n,4)
    l,b,p=links(U)
    # spin-normalized vector, full scalar trace
    def entry(end,path):
        M=np.mean(A[end,:,s,:]*path[:,None,None],axis=0)
        return np.trace(M@g[3]).real/4,np.trace(M).real
    v,sc=entry(fwd[3],l)
    u,bs=entry(fwd[3],b)
    w,_=entry(fwd[3,fwd[3]],l*l[fwd[3]])
    if idx==0:
        W=np.mean([np.trace(np.mean(U[:,j,None,None]*A[fwd[j],:,s,:],axis=0)@g[j]).real/4 for j in range(4)])/r
        assert abs(8*W-(np.mean(abs(E))-3))<1e-9
        assert -1e-10<=W<=(np.sqrt(13)-3)/8+1e-10
    return np.array([logR+logh,r,t,v,u,w,sc,bs,p,gap,idx])
def gauge(U):
    a=np.exp(1j*np.sin(s))
    return U*a[:,None]*a[fwd].T.conj()
def ess(x):
    return x.sum()**2/(x@x)
def report(X):
    lh,r,t,x,y,z,sc,bs,P,gap,index=X.T
    a=np.exp(lh-lh.max())
    b=a*r
    print('ESS h zero max-share %.5f %.5f %.7f'%(ess(a),ess(b),max(b)/sum(b)))
    print('minimum gap %.6f'%min(gap),'index counts',*np.unique(index.astype(int),return_counts=True))
    # Each estimator divides by sum(a*r), even though J may receive inaccessible terms.
    def mean(v):return a@v/b.sum()
    def display(name,v):
        f=mean(v)
        delta=a*(v-r*f)/b.mean()
        arms=[(a[j]@v[j])/b[j].sum() for j in (slice(len(b)//2),slice(len(b)//2,None))]
        print(name,'mean se halves %.8g %.8g %.8g %.8g'%(f,delta.std(ddof=1)/np.sqrt(len(b)),*arms))
    display('plaquette',r*P/(6*n))
    display('straight',x)
    display('staple',y)
    display('paired',x-y)
    if shape[3]>2:display('two',z)
    # Joint influence function for covariance. Check directly by symmetric tilt.
    f=mean(x)
    g0=mean(r*P)
    D=mean((x-r*f)*(P-g0))
    err=(a*((x-r*f)*(P-g0)-r*D)/b.mean()).std(ddof=1)/np.sqrt(len(b))
    def tilted(k):
        w=a*np.exp(k*P)
        return (w@x)/(w@r)
    delta=1e-5
    chk=(tilted(delta)-tilted(-delta))/(2*delta)
    assert abs(chk-D)<1e-8
    print('tilt derivative se check %.8g %.8g %.8g'%(D,err,chk))
    print('observed derivative contribution %.7g'%mean(t))
rng=np.random.default_rng(509)
for shape,N in [((2,2,2,2),160),((2,2,2,4),64)]:
    setup(shape)
    print('periods',*shape,'draws',N)
    U=np.ones((n,4),complex)
    U[:,3]=np.exp(1j*np.pi/shape[3])
    flat=evaluate(U,True)
    assert abs(flat[3]-flat[4])<1e-12 and flat[3]>0
    print('twisted flat vector %.9f'%(flat[3]/flat[1]))
    X=[]
    for j in range(N):
        U=np.exp(2j*np.pi*rng.random((n,4)))
        y=evaluate(U,j==0)
        if j==0:assert abs(y-evaluate(gauge(U))).max()<1e-9
        X.append(y)
    report(np.array(X))
U=np.exp(1j*flux((2,3,2,3)))
y=evaluate(U,True)
assert y[-1]==-1 and y[1]==0 and y[2]>0 and abs(y[3])+abs(y[4])<1e-12
assert abs(y-evaluate(gauge(U))).max()<1e-9
print('flux index',int(y[-1]),'gap %.8g c1_over_h %.8g'%(y[-2],y[2]))
print('flux axial staple scalar normalized %.9g %.9g'%(n*y[6]/y[2],n*y[7]/y[2]))
# Additional direction in the 34 flux plane. The plaquette phase fixes this ratio.
Y=eigh(Hmat(U),driver='evd')
Q=(G[:,None]*Y[1]*np.sign(Y[0]))@Y[1].T.conj()
v=svd(np.eye(4*n)+Q)[2][-1].conj().reshape(n,4)
def shift(j,v):return U[:,j,None]*v[fwd[j]]
c,d=[np.vdot(v,shift(j,v)).real for j in (2,3)]
st=U[:,2]*U[fwd[2],3]*U[fwd[3],2].conj()
u=np.vdot(v,st[:,None]*v[fwd[3]]).real
curvature=.5*np.linalg.norm(shift(2,shift(3,v))-shift(3,shift(2,v)))**2
assert curvature<=8*(2-c-d) and abs(curvature-.5)<1e-10
assert abs(d-n*y[6]/y[2])<1e-10 and abs(u-d/2)<1e-10
print('plane34 scalar2 scalar3 staple curvature %.8g %.8g %.8g %.8g'%(c,d,u,curvature))
C1=np.mean([np.vdot(v,shift(j,v)).real for j in range(4)])
C2=np.mean([np.vdot(v,shift(j,shift(j,v))).real for j in range(4)])
Rmean=abs(Y[0])@(abs(Y[1].conj().T@v.ravel())**2)
assert abs(4*C1-3-Rmean)<1e-10 and C2>=2*C1**2-1 and C1>.75
print('scalar sum rule Rmean C1 C2 %.9g %.9g %.9g'%(Rmean,C1,C2))
# Additional randomized check with every period >=3
setup((3,3,3,3))
U=np.exp(2j*np.pi*rng.random((n,4)))
B=G[:,None]*Hmat(U)
assert abs(np.linalg.norm(B-B.T.conj())**2-8*4*n)<1e-7
assert evaluate(U)[-1]==0
W=(abs(np.linalg.eigvalsh(Hmat(U))).mean()-3)/8
assert W>=1/56
print('3^4 single vector sum-rule control %.9g'%W)
print('gauge, cofactor limit and chirality controls passed')
