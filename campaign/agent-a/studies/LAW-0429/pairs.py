"""Units J=hbar=1. Two distinguishable particles in an otherwise empty network."""
from graphs import *
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import diags
from scipy.stats import binom
import math
def close(x,y):
    assert np.allclose(x,y,rtol=0,atol=3e-10),np.max(abs(x-y))
def exact(C,u,beta,t):
    n=len(C)
    a,v=np.linalg.eigh(C)
    a=np.clip(a,-16,16)
    a[np.abs(abs(a)-16)<1e-10]=16*np.sign(a[np.abs(abs(a)-16)<1e-10])
    # Krylov blocks with dummy decoupled eigenvectors at c=+-16
    v2=np.stack([(16+a)/64,(16-a)/32,(16+a)/64],axis=1)
    w=np.sqrt(v2)
    f=np.array([-8.,0.,8.])
    B=np.diag(f)[None,:,:]-u*w[:,:,None]*w[:,None,:]
    r,R=np.linalg.eigh(B)
    close(r**3+u*r**2-64*r+u*(2*a[:,None]-32),0)
    weights=(R.transpose(0,2,1)@w[:,:,None])[:,:,0]**2
    close(weights.sum(axis=1),1)
    amp=v@((weights*np.exp(-1j*r*t)).sum(axis=1)*v[0])
    # Free trace plus all rank-one corrections
    heat=n**2*math.cosh(4*beta)**2+(np.exp(-beta*r)-np.exp(-beta*f)).sum()
    return amp,heat
def full(A,u):
    n=len(A)
    P=np.zeros(n*n)
    P[::n+1]=1
    return -kron(csr_matrix(A),eye(n))-kron(eye(n),csr_matrix(A))-u*diags(P)
def direct(A,u,t):
    n=len(A)
    b=np.zeros(n*n)
    b[0]=1
    return expm_multiply(-1j*t*full(A,u),b)[::n+1]
if __name__=='__main__':
    for name,h in [('cell',cells(32)),('ring',torus(1,9))]:
        A=h.toarray()
        n=len(A)
        for u in [0.,3.,8.]:
            for t in [.2,.5,1.,2.]:
                z,heat=exact(abs(A),u,.5,t)
                close(z,direct(A,u,t))
                if u==8.:
                    p=abs(z)**2
                    print(name,'t %.2f double on distinct same side %.10f total double %.10f'%(t,p[1:n//2].sum(),p.sum()))
            if n==32:
                eig=np.linalg.eigvalsh(full(A,u).toarray())
                close(np.exp(-.5*eig).sum()/heat,1)
    print('24 full two-particle propagations and 3 direct partition checks')
    for name,h in [('cells',cells(256)),('line',torus(1,64)),('plane',torus(2,8)),('space',torus(3,4)),('lift',lift(8,429))]:
        C=abs(h.toarray())
        n=len(C)
        d=shortest_path(C,directed=False,unweighted=True,indices=0)
        z,heat=exact(C,8.,1.,2.)
        val=(np.sum(abs(z[d>1])**2),np.sum(abs(z[d>2])**2),math.log(heat),np.sum((C@C)**2)/n)
        print(name,'beyond1 %.9f beyond2 %.9f logZ %.9f fourth %.1f'%val)
        if name=='cells':base=heat
        else:assert heat<base
    # General signature on one complete cell at t=1
    A=cells(32).toarray()
    for u in [0.,8.]:
        p=abs(exact(abs(A),u,1.,1.)[0][1:16])**2
        print('u %.1f event %.10f'%(u,p.sum()))
