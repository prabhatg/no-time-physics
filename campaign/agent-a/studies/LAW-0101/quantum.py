"""Three-form rotor and an independent finite two-region readout."""
import numpy as np
from math import pi, comb, sqrt, sin, cos, exp
from scipy.linalg import expm,block_diag

def rot(t,theta,d,phi=.71):
    k=np.arange(-72,73.)
    p=k+np.asarray(theta)[...,None]
    mom=(np.exp(-.5*t*(p+d)**2+1j*p*phi)).sum(-1)
    z=phi-2*pi*k
    wind=sqrt(2*pi/t)*np.exp(-.5*z*z/t-1j*d*z+2j*pi*k*np.asarray(theta)[...,None])
    return mom,wind.sum(-1)
def rotor():
    data=[];err=0.
    for t in [.2,2.,12.]:
        for theta in [0.,.19]:
            base=rot(t,theta,0)[0]
            for d in [0.,.13,.5,1.]:
                x,y=rot(t,theta,d)
                err=max(err,abs(x-y))
                data.append([t,theta,d,x.real,x.imag,abs(x)**2,abs(x-y),cos(pi*(theta+d))**2])
                if d==1:assert abs(x-base*np.exp(-.71j))<1e-10
        for d in [0.,.13,.5,1.]:
            ave=rot(t,np.arange(512)/512,d)[0].mean()
            err=max(err,abs(ave-sqrt(2*pi/t)*np.exp(-.71**2/(2*t)-.71j*d)))
    print('Poisson and angle average max discrepancy',err)
    assert err<1.e-10
    np.savetxt('rotor.csv',data,delimiter=',',fmt='%.13g',header='t,theta,d,ReK,ImK,K2,error,two_path_plus',comments='')

def weights(N,p):
    return np.array([comb(N,k)*p**k*(1-p)**(N-k) for k in range(N+1)])
def splitter(N):
    a=np.diag(np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1)),1)
    return expm(-.25j*pi*(a+a.T))
def sectors(M):
    W=weights(M,.45);rows=[];worst=0.
    U=[splitter(N) for N in range(M+1)]
    for eta in [0,.1,1]:
        for b in [0,.35,1.2]:
            for d in [0,.2,.7,pi]:
                out=[]
                for N in range(M+1):
                    k=np.arange(N+1);j=k-N/2
                    psi=np.sqrt(weights(N,.5))*np.exp(-1j*(d*N+b*j+.037*(2*j)**2))
                    rho=np.outer(psi,psi.conj())*np.exp(-eta*(k[:,None]-k)**2)
                    P=(U[N]@rho@U[N].conj().T).diagonal().real
                    assert P.min()>-1e-12 and abs(P.sum()-1)<1e-11
                    val=2*(j@P)/max(N,1)
                    expected=exp(-eta)*sin(b)*cos(4*.037)**(N-1) if N else 0.
                    worst=max(worst,abs(val-expected))
                    out.append(val)
                rows.append([eta,b,d,out[14],W@out])
    assert worst<1e-10
    print('sector formula worst error',worst)
    R=np.array(rows)
    print('eta b d fixed_14 mixture',R[::4])
    assert np.ptp(R[:12,-1])>.001
    np.savetxt('internal.csv',R,fmt='%.12g',delimiter=',',comments='',header='eta,b,d,N14,weighted')
    # Coherent total-number state after uncomputing the known within-sector operations.
    k=np.arange(M+1)
    a=np.diag(np.sqrt(k[1:]),1)
    kick=expm(-.08j*(a+a.T))
    shift=np.diag(np.ones(M),1)
    for d in [0,.2,.7,pi]:
        state=np.exp(-1j*d*k)*np.sqrt(W)
        y=(state.conj()@shift@state).real
        measured=k@abs(kick@state)**2/M
        mixed=k@(abs(kick)**2@W)/M
        print('d external coherence drive mean fraction mixture',d,y,measured,mixed)
        if d==.7:assert abs(measured-mixed)>.001
    print('pure QFI for d and b',4*(k*k@W-(k@W)**2),k@W)
    # Full Hilbert space evolution, common d phase, no which-path record.
    for size in [8,M]:
        psi=np.concatenate([sqrt(w)*np.sqrt(weights(N,.5)) for N,w in enumerate(weights(size,.45))])
        u=block_diag(*U[:size+1])
        n=np.concatenate([np.arange(N+1) for N in range(size+1)])
        m=np.concatenate([np.arange(N,-1,-1) for N in range(size+1)])
        psi*=1.
        psi=psi*np.exp(-1j*(.7*(n+m)+.35*(n-m)/2+.037*(n-m)**2))
        evolved=u@psi
        twirl=np.outer(psi,psi.conj())*((n+m)[:,None]==(n+m))
        mixed=(u@twirl@u.conj().T).diagonal().real
        error=np.max(abs(abs(evolved)**2-mixed))
        print('full dim coherent vs mixture distribution',len(psi),error)
        assert error<1e-10
        # A swap across totals is supplied by an external reference only.
        if size==M:assert abs((mixed@((n-m)/np.maximum(1,n+m)))-R[6,-1])<1e-10
    # A finite reference supplies a second allocation. A relative exchange measures cos(b).
    for d in [0,.2,.7,pi]:
        pair=np.exp(-1j*np.array([d,d+.35]))/sqrt(2)
        assert abs(abs(sum(pair)/sqrt(2))**2-cos(.35/2)**2)<1e-12
if __name__=='__main__':rotor();sectors(32)
