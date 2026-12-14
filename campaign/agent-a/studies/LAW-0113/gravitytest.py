"""Mass-eigenvalue phases, conditional position, weak limit, dense and causal cross-checks."""
from law import *
from scipy.linalg import expm,eigh
from scipy.special import comb as binom
a0,u0=mu
step=.02
def distribution(L):
    m,V=basis(L)
    w=binom(L,np.arange(L+1))*2.**(-L)
    assert max(abs(w-V[0]**2))<1e-12
    return m,V,w
def theta(t,x=step):
    return -(s(a0+x)-s(a0))*delta[1]*t/h
def ramsey():
    file,w=table('ramsey','L t kind rms fphase visibility coherenceRe coherenceIm contrastError optimalD pointerD weakV meanPointer0 meanPointer1')
    for L in (64,128):
        m,V,p=distribution(L)
        # Three point measure with exactly matched mean and variance in index.
        q=np.zeros(L+1);q[L//2]=1-1/L;q[[0,-1]]=1/(2*L)
        zero=np.zeros(L+1);zero[L//2]=1
        for t in (0.,3.,7.55,9.5,19.,T):
            phase=theta(t)
            for lab,r0 in [('launch',p),('sharp',zero),('matched',q)]:
                g=H(a0+step,u0+delta[1]*m)-H(a0,u0+delta[1]*m)
                z=r0@np.exp(-1j*(g-g[L//2])*t/h)
                exact=r0@np.exp(1j*phase*m)
                if lab=='launch':assert abs(exact-np.cos(phase/2)**L)<1e-12
                assert abs(z-exact)<1e-9
                chi=np.sign(V[0])*np.sqrt(r0)
                amps=[]
                for x in [0.,step]:
                    E=H(a0+x,u0+delta[1]*m)
                    amps.append(V@(chi*np.exp(-1j*(E-H(a0+x,u0))*t/h)))
                P,Q=abs(np.array(amps))**2
                D=sqrt(max(0.,1-abs(z)**2));dp=.5*abs(P-Q).sum()
                assert dp<=D+1e-7
                w([L,t,lab,delta[1]*sqrt(r0@(m*m)),phase,abs(z),z.real,z.imag,abs(z-exact),D,dp,
                    abs(r0@np.exp(1j*step*delta[1]*m*t/(b*h))),P@np.arange(L+1),Q@np.arange(L+1)])
    file.close()
def view():
    g,put=table('clock','L t law meanA meanB devA devB terminalPair corrTV purityA mutualBits')
    for L in (64,128):
        j,V,q=distribution(L)
        for t in np.linspace(0,19,153):
            for rule in ('spectral','linear','weak'):
                P=position(L,t,a0,u0,rule)
                x,y=P.sum(axis=1),P.sum(axis=0)
                X=j+L/2
                purity=1
                if rule!='linear':
                    # Conditional outer overlap is again the binomial characteristic function.
                    a=a0+delta[0]*j
                    z=s(a) if rule=='spectral' else -a/b
                    ell=(z[:,None]-z[None,:])*delta[1]*t/h
                    purity=q@(np.cos(ell/2)**(2*L))@q
                put([L,t,rule,x@X,y@X,x@((X-x@X)**2),y@((X-y@X)**2),P[-1,-1],
                    abs(P-np.outer(x,y)).sum()/2,purity,entropy(x)+entropy(y)-entropy(P)])
    g.close()
def weak():
    g,put=table('weak','scale mixed approx ratio derivativeA derivativeB')
    for sc in [1.,.1,.01,.001,.0001,1e-5]:
        a,u=mu*sc
        x=.02*sc;y=.003*sc
        mix=y*(s(a+x)-s(a))
        naive=-x*y/10
        put([sc,mix,naive,mix/naive,*rates(a,u)])
    g.close()
def dense():
    for L in (4,8,12):
        j,V,w=distribution(L)
        K=np.diag(np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1))/2,1);K+=K.T.copy()
        I=np.eye(L+1)
        A=I*a0+delta[0]*K;B=I*u0+delta[1]*K
        F=A-A@A/8
        # Independent matrix square root, separate small Hamiltonian exponential.
        val,U=eigh(I-F/5)
        root=(U*np.sqrt(val))@U.T
        M=np.kron(F,I)+np.kron(root,B)-np.kron(I,B@B)/20
        t=7.55
        seq=expm(-1j*t*(M-np.eye(len(M))*H(a0,u0))/h)[:,0]
        P=abs(seq.reshape(L+1,L+1))**2
        err=abs(P-position(L,t,a0,u0)).max()
        print('dense',L,err)
        assert err<1e-8
def late():
    # Intervene on outer source only. Permute a fixed total within energy-degenerate sectors.
    m,V,w=distribution(128)
    for t in [3.,7.55,T]:
        x=theta(t)
        a=w@np.exp(1j*x*m)
        # Add a fresh local register. Swap each |m,0> for |0,m> preserving total.
        c=np.diag(np.sqrt(w))
        z=np.sum(abs(c)**2*np.exp(1j*x*m)[None,:])
        print('compensated transfer',t,abs(z-a),'uncompensated',1-abs(a))
        assert abs(a-z)<1e-12
if __name__=='__main__':ramsey();view();weak();dense();late()
