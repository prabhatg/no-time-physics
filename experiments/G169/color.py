"""Heavy SU(3) matter on a graph with two independent parallel gauge links."""
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh, expm, block_diag
from scipy.optimize import brentq

def generators():
    out=[]
    for i,j in ((0,1),(0,2),(1,2)):
        mat=np.zeros((3,3), complex)
        mat[i,j]=mat[j,i]=.5
        out.append(mat.copy())
        mat[i,j],mat[j,i]=-.5j,.5j
        out.append(mat)
    return out+[np.diag([1,-1,0])/2,np.diag([1,1,-2])/(2*np.sqrt(3))]

def powers(degree):
    return [(p,q,m) for m in (0,1,-1) for p in range(degree+1-abs(m))
            for q in range(degree+1-p-abs(m))]

def gram(A,B):
    return A.reshape(-1,A.shape[-1]).conj().T@B.reshape(-1,B.shape[-1])

def grad_basis(z, labels, T):
    """Left-link differential dF[ iT W ] at a diagonal W."""
    tr=z.sum(axis=1)
    dtr=1j*z@np.diag(T)
    polys=[tr**p*tr.conj()**q for p,q,m in labels]
    grad=np.zeros((len(z),3,3,len(labels)),complex)
    generator_value=np.zeros_like(grad)
    for col,((p,q,m),f) in enumerate(zip(labels,polys)):
        df=np.zeros_like(f)
        if p: df+=p*tr**(p-1)*tr.conj()**q*dtr
        if q: df+=q*tr**p*tr.conj()**(q-1)*dtr.conj()
        w=z**m
        generator_value[:,:,:,col]=1j*T[None,:,:]*(f[:,None]*w)[:,None,:]
        grad[:,range(3),range(3),col]=df[:,None]*w
        if m==1:
            grad[:,:,:,col]+=1j*T[None,:,:]*(f[:,None]*z)[:,None,:]
        elif m==-1:
            grad[:,:,:,col]-=1j*T[None,:,:]*(f[:,None]*z.conj())[:,:,None]
    return grad,generator_value

@lru_cache(None)
def basis(degree,N=17):
    a,b=np.meshgrid(2*np.pi*np.arange(N)/N,2*np.pi*np.arange(N)/N)
    z=np.exp(1j*np.stack([a.ravel(),b.ravel(),-a.ravel()-b.ravel()],axis=1))
    vang=np.prod([abs(z[:,i]-z[:,j])**2 for i,j in ((0,1),(0,2),(1,2))],axis=0)
    weight=vang/(6*N*N)
    labels=powers(degree)
    tr=z.sum(axis=1)
    values=np.stack([tr[:,None]**p*tr[:,None].conj()**q*z**m for p,q,m in labels],axis=-1)
    wd=values*np.sqrt(weight[:,None,None]/3)
    S=gram(wd,wd)
    # Whiten the Gram matrix: R maps orthonormal coefficients to monomial coefficients.
    e,u=eigh(S)
    if min(e)<1e-10:
        raise ArithmeticError(f"singular basis: {min(e)}")
    R=u/np.sqrt(e)[None,:]
    ortho=lambda m:R.conj().T@m@R
    e0=np.zeros(S.shape,complex)
    e1=np.zeros_like(e0)
    for t in generators():
        d, gen=grad_basis(z,labels,t)
        w=np.sqrt(weight[:,None,None,None]/3)
        bgrad=w*d
        a1=w*(gen-d)
        g=gram(bgrad,bgrad)
        e0+=2*g
        e1+=g+gram(a1,a1)
    e0*=3/8
    e1*=3/8
    n=len(labels)
    identity=np.zeros(n)
    identity[labels.index((0,0,0))]=1
    u0=R.conj().T@S@identity
    ecal=(e1[0,0].real/S[0,0].real,e0[0,0].real)
    return dict(values=values,weight=weight,R=R,Z=z,labels=labels,n=n,u0=u0,
                e0=ortho(e0),e1=ortho(e1),loop=ortho(gram(wd,z.sum(axis=1)[:,None,None]*wd)),
                transport=ortho(gram(wd,z[:,:,None]*wd)),cal=ecal)

class Meson:
    def __init__(self,degree,K,J,phi=0,N=17):
        self.a=a=basis(degree,N)
        loop=a['loop']
        magnetic=-K*(loop+loop.conj().T)/2
        self.h0=a['e0']+magnetic
        hop=-J*(np.eye(a['n'])+np.exp(1j*phi)*a['transport'])
        self.h=block_diag(self.h0,a['e1']+magnetic)
        n=a['n']
        self.h[n:,:n]=hop
        self.h[:n,n:]=hop.conj().T
        self.v=np.r_[a['u0'],np.zeros(n)]
        self.e,self.u=eigh(self.h)
        self.w=self.u.conj().T@self.v
        self.herm=np.max(abs(self.h-self.h.conj().T))

    def state(self,s):
        return self.u@(np.exp(-1j*self.e*s)*self.w)

    def p1(self,v):
        return float(np.linalg.norm(v[self.a['n']:])**2)

    def color(self,v):
        a=self.a
        fields=a['values']@(a['R']@v[:a['n']])
        scalar=fields.mean(axis=1)
        singlet=a['weight']@abs(scalar)**2
        octet=a['weight']@np.mean(abs(fields-scalar[:,None])**2,axis=1)
        return singlet,octet

    def pinned(self):
        # The scalar sector is exactly closed when J=0. Diagonalize only that
        # sector to impose an on-site singlet rather than allowing its octet.
        a=self.a
        Q=np.linalg.inv(a['R'])[:,[i for i,(_,_,m) in enumerate(a['labels']) if m==0]]
        Q=np.linalg.qr(Q)[0]
        _,u=eigh(Q.conj().T@self.h0@Q)
        return Q@u[:,0]

    def loop_and_transfer(self,initial):
        a=self.a
        wilson=np.vdot(initial,a['loop']@initial)/3
        y=self.h[a['n']:,:a['n']]@initial
        return wilson,float(np.vdot(y,y).real)

class Reference:
    def __init__(self):
        q=np.arange(-9,10)
        self.H=np.diag(q.astype(float)**2)-.3*(np.eye(19,k=1)+np.eye(19,k=-1))
        self.e,self.u=eigh(self.H)
        self.w=self.u[9,:].copy()
        P=np.zeros((19,19)); P[9,9]=1
        self.I=1j*(self.H@P-P@self.H)
    def state(self,s):
        return self.u@(np.exp(-1j*self.e*s)*self.w)
    def reading(self,s):
        return float(abs(self.state(s)[9])**2)
    def sign_current(self,s):
        v=self.state(s)
        return float(np.vdot(v,self.I@v).real)
    def hits(self,target):
        f=lambda s:self.reading(s)-target
        bounds=[]
        for s in np.arange(.02,30.001,.02):
            if f(s-.02)*f(s)<0:
                bounds.append(brentq(f,s-.02,s))
                if len(bounds)==2: return bounds
        raise RuntimeError("missing clock crossing")

def identities():
    """Verify the local transformation rule and both gradients by finite differences."""
    t=generators()
    ga=expm(.41j*(t[0]+t[7])); gb=expm(-.63j*(t[3]-t[6]))
    angles=np.array([.23,.57,-.80])
    z=np.exp(1j*angles); W=np.diag(z)
    labels=powers(4)
    def evalf(A,B,site):
        U=A.conj().T@B
        tr=np.trace(U)
        return np.stack([(A if site else np.eye(3))@(tr**p*tr.conjugate()**q*np.linalg.matrix_power(U,m)) for p,q,m in labels],axis=-1)
    eye=np.eye(3)
    eps=2e-6
    worst=0.; gauge=0.
    for site in (0,1):
        transformed=evalf(gb@eye@ga.conj().T,gb@W@ga.conj().T,site)
        expected=np.einsum('ij,jkn,kl->iln',gb if site else ga,evalf(eye,W,site),ga.conj().T)
        gauge=max(gauge,np.max(abs(transformed-expected)))
        for T in t:
            d,v=grad_basis(z[None,:],labels,T)
            up=expm(1j*eps*T); down=up.conj().T
            for link,analytic in [('A',site*v[0]-d[0]),('B',d[0])]:
                y=(evalf(up,W,site)-evalf(down,W,site)) if link=='A' else (evalf(eye,up@W,site)-evalf(eye,down@W,site))
                worst=max(worst,np.max(abs(y/(2*eps)-analytic)))
    a=basis(3)
    return max(abs(a['cal'][0]-.5),abs(a['cal'][1])),worst,gauge
