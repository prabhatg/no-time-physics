"""Staggered tensor alphabet. Kernels in an orthonormal six-component basis."""
import itertools as it
import numpy as np
from math import pi,sqrt
from scipy.special import roots_legendre
tau=.5
pairs=list(it.combinations_with_replacement(range(3),2))
eye=np.eye(3)
offs=np.array([eye[i]+eye[j] for i,j in pairs])/2
B=np.array([(np.outer(eye[i],eye[j])+np.outer(eye[j],eye[i]))/(2 if i==j else sqrt(2)) for i,j in pairs])
def symbol(N):
    k=np.array(np.meshgrid(*([np.fft.fftfreq(N)*2*pi]*3),indexing='ij')).reshape(3,-1).T
    K=2*np.sin(k/2)
    s=(K*K).sum(1)
    P=s[:,None,None]*eye-K[:,:,None]*K[:,None,:]
    A=P[:,None,:,:]@B@P[:,None,:,:]
    A-=.5*P[:,None,:,:]*np.trace(P[:,None,:,:]@B,axis1=2,axis2=3)[:,:,None,None]
    C=A.reshape(len(s),6,9)@B.reshape(6,9).T
    eig=np.linalg.eigvalsh(C)
    assert abs(eig[:,:4]).max()<1.e-10
    assert abs(eig[:,4:]-s[:,None]**2).max()<1.e-10
    assert abs(np.einsum('nakl,nk->nal',A,K)).max()<1.e-10
    assert abs(np.trace(A,axis1=2,axis2=3)).max()<1.e-10
    return k,s,C
def block(k,s,C,ev):
    om=np.arccos(1-tau*tau*s/2)
    f=tau/(2*np.where(s==0,1,np.sin(om)))
    amp=np.stack([np.exp(1j*(k@(np.array(x)+offs[a])-om*n)) for n,x,a in ev],axis=1)
    out=np.empty((len(ev),len(ev)),complex)
    for i,(_,_,a) in enumerate(ev):
        for j,(_,_,b) in enumerate(ev):
            out[i,j]=np.mean(f*C[:,a,b]*amp[:,i]*amp[:,j].conj())
    assert np.linalg.eigvalsh(out).min()>-1.e-10
    return out
def checks():
    N=17
    k,s,C=symbol(N)
    v=np.arange(N**3)
    r=np.stack(np.unravel_index(v,(N,N,N)),1)
    phase=np.exp(1j*(k@offs.T))
    d=offs[:,None]-offs[None,:]
    radius=abs((r[:,None,None,:]+d+N/2)%N-N/2).sum(-1)
    x=np.zeros_like(s)
    y=np.full_like(s,tau)
    for n in range(1,7):
        g=C*y[:,None,None]*phase[:,:,None]*phase[:,None,:].conj()
        h=np.fft.ifftn(g.reshape(N,N,N,6,6),axes=(0,1,2)).reshape(-1,6,6)
        assert abs(h.imag).max()<1.e-10
        assert abs(h[radius>n+1]).max()<1e-10
        assert abs(h[radius==n+1]).max()>1.e-8
        print(n,'support',n+1,'edge amplitude %.9g'%abs(h[radius==n+1]).max())
        x,y=y,(2-tau*tau*s)*y-x
    # Two overlapping records, evaluated independently from the full translation-invariant spectrum
    rows=[(n,(x,0,0),a) for n in range(5) for x in range(-2,3) if abs(x)+abs(n-2)<=2 for a in [0,1,3]]
    a=[p for p in rows if p[1][0]<=0]
    b=[p for p in rows if p[1][0]>=0]
    j=[p for p in a if p in b]
    G=block(k,s,C,rows)
    def restrict(a,ev):
        u=[a.index(q) for q in ev]
        return np.ix_(u,u)
    A=block(k,s,C,a);D=block(k,s,C,b)
    assert np.max(abs(A[restrict(a,j)]-D[restrict(b,j)]))<1e-10
    assert np.max(abs(G[restrict(rows,a)]-A))<1e-10
    assert np.max(abs(G[restrict(rows,b)]-D))<1e-10
    print("lattice",N,"modes",2*(N**3-1),"records union A B common",len(rows),len(a),len(b),len(j))
    print("commutator max %.10g rank"%(2*abs(G.imag).max()),np.linalg.matrix_rank(G.imag,tol=1e-9))
    print('positive global restriction, same real classical covariance, classical commutator 0')
def ratio(n,m):
    # integrate kz analytically on the infinite lattice, positive separation in z
    u,w=roots_legendre(m)
    r=4*np.sin((u+1)*pi/4)**2
    z=r[:,None]+r
    d=2*np.arcsinh(np.sqrt(z)/2)
    f=z*z*np.exp(-d*n)/(4*np.sinh(d))
    return (w@f@w)/4*pi*n**5/3
if __name__=="__main__":
    checks()
    for r in [4,8,16,32,64]:
        a,b=ratio(r,160),ratio(r,320)
        print('r',r,'static ratio %.10f %.10f'%(a,b))
        assert abs(a-b)<1.e-6
    assert abs(b-1)<.01
