"""All trials counted. Store the complete 3x3 outcome table in every setting."""
from transport import *
from math import log
import itertools
Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
K=3; N=2*K+1
p=profile(K)
u=p@shift(K,1)[:N]@p
Aops=[Z,X];Bops=[(Z+sg*u*X)/sqrt(1+u*u) for sg in [1,-1]]
rng=np.random.default_rng(306000)
def marginal(W):
    return np.trace(W.reshape(2,2,2,2),axis1=1,axis2=3)
def totals(eta,W,name):
    S=exact=var=0
    count=100000
    for i,a in enumerate(Aops):
        for j,b in enumerate(Bops):
            sgn=(-1)**(i*j)
            out=lambda op:[eta*(I+op)/2,eta*(I-op)/2,(1-eta)*I]
            P=np.array([np.trace(W@np.kron(l,r)).real for l in out(a) for r in out(b)])
            assert P.min()>-1e-12 and abs(P.sum()-1)<1e-12
            obs=rng.multinomial(count,P.clip(min=0))
            aout=np.outer([1,-1,1],[1,-1,1]).ravel()
            exact+=sgn*(P@aout);S+=sgn*(obs@aout)/count
            var+=(1-(P@aout)**2)/count
            line('trial',name,eta,i,j,*obs)
            assert abs(np.kron(a,I)@np.kron(I,b)-np.kron(I,b)@np.kron(a,I)).max()<1e-12
    predicted=2*eta**2*(1+u*2*W[0,3].real)/sqrt(1+u*u)+2*(1-eta)**2
    assert abs(exact-predicted)<1e-12 and abs(S-exact)<5*sqrt(var)
    line('CHSH',name,eta,exact,S,sqrt(var),(S-exact)/sqrt(var))
    if exact>2:
        line('nominal five SE per setting',name,eta,int(np.ceil(count*25*var/(exact-2)**2)))
def channel(rho,q):
    U0=shift(K,0);U1=shift(K,q)
    # direct isometry onto two spins times their records, then trace records
    R=np.zeros((4,2*N,4,2*N),complex)
    for i,U in zip([0,3],[U0,U1]):
        for j,V in zip([0,3],[U0,U1]):R[i,:,j,:]=U@rho@V.T/2
    W=np.trace(R,axis1=1,axis2=3)
    assert np.allclose(marginal(W),I/2)
    assert abs(W[0,3]*2-coh(rho,q,0))<1e-10
    # fixed phase applied to both records AFTER the branch cannot change W
    n=np.tile(np.arange(-K,K+1),2)
    D=np.exp(-1j*n**2*.73)
    assert np.allclose(np.trace(R*D[None,:,None,None]*D.conj()[None,None,None,:],axis1=1,axis2=3),W)
    return W
rho=np.outer(p,p)
for eta in [1.,.9,.85]:
    for q in [1,2,3,0]:
        W=channel(rho,q) if q else channel(np.diag(p*p),1)
        totals(eta,W,'q'+str(q) if q else 'incoherent')
# Eraser for a blocked single branch, vacuum record in and distinct orthogonal tag out.
W=np.zeros((4,4))
for v in [1,-1]:
    state=np.array([1.,0,0,v])/2
    fix=np.kron(I,np.diag([1,v]))
    W+=np.outer(fix@state,fix@state)
assert np.allclose(W,channel(rho,0))
line('conditional flag recovery, W03',W[0,3])
# All m>0 shells and both signs; test quadratic work formula and linear rival.
for k in range(1,21):
    x=profile(k);n=np.arange(-k,k+1);s=x*x
    G=coh(np.outer(x,x),2,0).real
    works=[]
    for H in [n*n,abs(n)]:
        de=np.diff(H)
        w=((s[:-1]-s[1:])@de)/2
        f=(x[1:]*x[:-1])@np.exp(1j*pi*de/4)
        works.extend([w,f.real])
    assert abs(G-works[0])<1e-12
    line('calorimetry',k,G,*works)
# Proof of distinguishability of coherent routing from an independent classical mixture
# in the chosen measurement bases: heat is the same; spin XX differs by u.
for R in [rho,np.diag(p*p)]:
    w=channel(R,1)
    line('XX, energy',np.trace(w@np.kron(X,X)).real,np.diag(R)[:-1]@np.diff(np.arange(-K,K+1)**2))
