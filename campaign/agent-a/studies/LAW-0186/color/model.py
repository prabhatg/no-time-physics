from scipy.special import iv
import numpy as np
from math import sqrt,log,asinh
m=.1;h=.25;beta=2.
d=m*sqrt(m*m+4*h)
e0=2*asinh(m/(2*sqrt(h)))
xi=np.exp(-e0)
def fmt(z):return ' '.join('%.9g'%x for x in np.atleast_1d(z))
def angular(n,l):
    if n==1:
        U=np.exp(2j*np.pi*np.arange(l)/l)[:,None]
        return U,np.ones(l)
    a,b=np.meshgrid(np.exp(2j*np.pi*np.arange(l)/l),np.exp(2j*np.pi*np.arange(l)/l))
    c=(a*b).conj()
    W=abs((a-b)*(a-c)*(b-c))**2/6
    assert abs(W.mean()-1)<1e-12
    return np.column_stack([t.ravel() for t in [a,b,c]]),W.ravel()
def averages(n,l):
    U,W=angular(n,l)
    z=U.sum(1)
    weights=W*np.exp(beta*z.real/n)
    A=abs(z)**2-1 if n==3 else np.ones_like(W)
    vals=np.column_stack([z.real/n,A/(8 if n==3 else 1),((z*z+(U**2).sum(1))/(n*(n+1))).real])
    c=np.average(vals,axis=0,weights=weights)
    # same Gaussian mobile matter around an independent 5-cover cycle
    sea=np.prod(1/(1-2*xi**5*U.real+xi**10),axis=1)
    dressed=np.average(vals,axis=0,weights=W*sea)
    return np.r_[c,np.average(vals,axis=0,weights=W),dressed]
def scatter(n,l=128):
    c=averages(n,l);assert max(abs(c-averages(n,2*l)))<1e-11
    if n==1:
        assert abs(c[0]-iv(1,beta)/iv(0,beta))<1e-13 and abs(c[8]-xi**10)<1.e-11
    return c[:3]
class Strip:
    def __init__(self,n,L,q=0.):
        shifted=m*m+2*q*h
        self.xi=np.exp(-2*asinh(sqrt(shifted)/(2*sqrt(h))))
        d=sqrt(shifted*(shifted+4*h))
        assert d>q*h
        self.n=n;self.L=L
        self.rep=scatter(n)
        delta=np.diff(np.eye(L+1),axis=0)
        G=d*np.linalg.inv(d*np.eye(L+1)+h/2*(delta.T@delta-2*q*np.eye(L+1)))
        self.g=G
        self.ip,self.jp=np.indices(G.shape).reshape(2,-1)
        self.p=len(self.ip)
        self.W=np.kron(G,G)
        self.B=(G-np.eye(L+1)).ravel()/sqrt(n)
    def vacuum(self):
        J=self.n*self.B
        H=self.W+np.outer(J,J)
        P=np.block([[np.ones((1,1)),J[None,:]],[J[:,None],H]])
        K=np.r_[1,self.xi**2*self.rep[0]**abs(self.ip-self.jp)]
        e,Y=np.linalg.eigh(P@(K[:,None]*P))
        self.w0=e[-1];self.v=Y[:,-1]
    def sector(self,a,b):
        n=self.n;p=self.p;W=self.W;B=self.B
        A,D,S=self.rep
        r=b-a;assert r>0
        # Raw vacuum and screened pairing basis B,D. U(1) has B=D only.
        c=1 if n==1 else 2
        metric=np.eye(c)+(np.ones((c,c))-np.eye(c))/n
        g=np.kron(metric,np.eye(p))
        M=np.kron(metric,W)
        mu=np.concatenate([B,n*B] if c==2 else [B])
        x=np.block([[np.ones((1,1)),mu[None,:]],[mu[:,None],M+np.outer(mu,mu)]])
        O=np.zeros_like(g);K=[A**r];J=[]
        for q,(i,j) in enumerate(zip(self.ip,self.jp)):
            u,v,y,z=sorted([a,b,i,j])
            base=self.xi**2*A**(v-u+z-y);k=y-v
            single=lambda t0,t1:max(t0)<=min(t1) or max(t1)<=min(t0)
            direct=single([a,b],[i,j]);cross=single([a,i],[j,b])
            if n==1:
                O[q,q]=1;K.append(base*(1 if direct or cross else S**k))
            else:
                idx=np.ix_([q,p+q],[q,p+q])
                if direct or cross:
                    G=np.array([[1,-1/sqrt(n*n-1)],[0,n/sqrt(n*n-1)]])
                    O[idx]=G[::-1] if direct else G
                    K.append(base);J.append(base*D**k)
                else:
                    O[idx]=np.array([[1,1],[1,-1]])/np.sqrt([2+2/n,2-2/n])
                    K.append(base*S**k);J.append(base*A**k)
        assert np.max(abs(O.T@g@O-np.eye(c*p)))<1.e-11
        X=np.block([[np.ones((1,1)),np.zeros((1,c*p))],[np.zeros((c*p,1)),O]])
        V=X.T@x@X
        T=V@(np.array(K+J)[:,None]*V)
        e,Y=np.linalg.eigh(T)
        # Inserting the static source string on the corrected vacuum.
        v=np.r_[self.v[0],O.T@g@np.r_[np.zeros((c-1)*p),self.v[1:]]]
        y=(v@Y)**2
        assert abs(sum(y)-1)<1e-10
        t=e/self.w0
        eff=lambda lag: -log((y@t**(lag+1))/(y@t**lag))
        # Smallest subspace {string, fully screened pair}.
        u=[0,1+a*(self.L+1)+b]
        f=x[np.ix_(u,u)]
        mini=-log(np.linalg.eigvalsh(f@(np.array([[A**r],[self.xi**2]])*f))[-1])
        return [-r*log(A),mini,-log(t[-1]),y[-1],eff(0),eff(2),eff(8),eff(32),min(t),-log(t[-2])]
if __name__=='__main__':
    print('d E0 xi',fmt([d,e0,xi]))
    for n in [1,3]:
        print('N Wilson(3,8,6) Haar, scalar dressed',n,fmt(averages(n,128)))
        print('N L a b pure small full overlap eff(0,2,8,32) minRatio secondE')
        for L in [8,12,16]:
            H=Strip(n,L);H.vacuum()
            for r in ([1,2,3,4,5,6,7,8,10,12] if L==12 else [1,2,4,6,8]):
                a=(L-r)//2
                print(n,L,a,a+r,fmt(H.sector(a,a+r)))
