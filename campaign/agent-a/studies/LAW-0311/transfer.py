"""Independent low-rank and gauge controls. All ties in the Weyl witness are kept."""
from run import *
from fractions import Fraction as F
def factors(A):
    u,w,v=np.linalg.svd(A,full_matrices=False)
    left=(u*w)@u.T;right=(v.T*w)@v
    return left,right
def efficiency(A,x,g):
    L,R=factors(A)
    return (g@A@x)**2/((x@R@x)*(g@L@g))
for s in [1,2,4,8,16]:
    k=s**4
    A=np.array([[1.,sqrt(k)],[1.,0.]])
    L,R=factors(A)
    # permutation quotient of all spectator minima
    eta=efficiency(A,np.array([1.,0]),np.array([1.,0]))
    exact=F(k+2+2*s*s,(k+1+s*s)*(s*s+2))
    assert abs(eta-float(exact))<1e-10
    assert abs(L[0,0]-(k+1+s*s)/sqrt(k+2+2*s*s))<1e-10
    assert abs(R[0,0]-(s*s+2)/sqrt(k+2+2*s*s))<1e-10
    log('hidden',s,k,exact,eta,s*s*eta)
for m in [1,2,4,8]:
    # Weyl budget p=floor(N^.75) equals k for k=64 m³, N=4mk
    k=64*m**3;n=4*m*k
    assert n**3==k**4
    A=np.kron(np.array([[1.,1],[1,0]]),np.ones((m,m)))
    u,w,v=np.linalg.svd(A,full_matrices=False)
    z=w[0]*np.outer(u[:,0],v[0])
    assert np.max(abs(z[m:,m:]-1/sqrt(5)))<1e-10
    log('weyl replicated',m,k,n,w[0]/m,w[1]/m,z[-1,-1])
# Gauge flux. Index 0=source, 1=short middle, 2=long middle, 3=long next, last=sink.
alpha=1/(2*pi*sqrt(6)*16)
h=1+c*U;d=-c*U**2/2;e=c*U**3/3
coefs=[[h,d,e],[-h/D**2,h*h/D**3-d/D**2,-h**3/D**4+2*h*d/D**3-e/D**2]]
def closed(N,z):
    T=np.zeros((N,N),complex)
    T[1,0]=T[2,0]=T[-1,1]=1
    if N==5:T[3,2]=1
    T[-1,-2]=z
    # use cover weights plus the single interior layer if present
    H=T@T
    H[-1,0]=0
    return alpha*(3*T-4*H)
def evaluate(X):
    G=D*np.eye(len(X))+X
    for j in range(1,len(X)):
        G+=c*(-1)**(j+1)*U**j/j*np.linalg.matrix_power(X,j)
    return G,np.linalg.inv(G)
rng=np.random.default_rng(311660)
for N in [4,5]:
    for phi in [0,pi/2,pi]:
        tr=[]
        for z in [1,np.exp(1j*phi),np.exp(-1j*phi)]:
            X=closed(N,z);g=np.diag(np.exp(2j*pi*rng.random(N)))
            outputs=evaluate(X)
            ans=[]
            for M,T,(u,v,w) in zip(outputs,evaluate(g@X@g.conj().T),coefs):
                A=9*alpha**2*v
                B=A if N==4 else -24*alpha**2*v+27*alpha**3*w
                assert np.max(abs(T-g@M@g.conj().T))<1e-10
                assert abs(M[-1,0]-A-B*z)<1e-12
                assert np.linalg.norm(T@np.ones(N)-g@M@np.ones(N))>1e-7
                ans.append((abs(M[-1,0])**2-A*A-B*B)/(2*A*B))
                if z==1 and phi==0:log('arms',N,A,B)
            tr.append(ans)
        target=(1+2*np.cos(phi))/3
        assert np.max(abs(np.mean(tr,0)-target))<1e-9
        log('flux n phi G K Su3G Su3K',N,phi,*tr[1],*np.mean(tr,0))
# Hidden extension changes optimal past direction. x,y,z common initial sites, x→y, z isolated.
for w in [0.,1.]:
    A=np.array([[1.,0],[w,1.]])
    eta=efficiency(A,np.array([0.,1]),np.array([0.,1]))
    log('blind z',w,eta)
    assert abs(eta-1/(1+w/5))<1e-10
# Sufficient Frobenius condition diagnostic, same seeds
rng=np.random.default_rng(311659)
for M in [128,256,512,1024]:
    for i in range(8):
        x=sprinkle(rng,rng.poisson(M));n=len(x)
        B=order(x);X=(3.*(B==1)-4.*(B==2))/(2*pi*sqrt(6))
        J=generator(x)
        log('norms',M,i,n,*[np.sum(Z*Z)/n**1.5 for Z in (X-X.T,J)])
