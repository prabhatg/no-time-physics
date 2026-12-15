"""Positive compact transfer on neutral two-link ring, continuous angles."""
import numpy as np
from scipy.special import roots_laguerre,ive
from scipy.linalg import eigh
import sys
h=.25; m=.1; beta=2.
def fmt(*a):return ' '.join('%.8g'%x if abs(x)>5.e-12 else '0' for x in a)
def calc(free,K,R,alpha=.6,cut=22):
    print('case',int(free),K,R,alpha,cut,flush=True)
    nn=np.arange(-K,K+1)
    if free:
        i=nn; j=np.zeros_like(i)
    else:
        i,j=np.indices((len(nn),len(nn))).reshape(2,-1)-K
    flux=np.ones(len(i)) if free else ive(i,beta)*ive(j,beta)/ive(0,beta)**2
    x,w=roots_laguerre(R)
    x/=alpha;w/=alpha
    xr=np.sqrt(x)
    g=2*h*np.outer(xr,xr)
    e=np.exp(-h*(xr[:,None]-xr)**2)
    bases=[]
    for n in range(np.max(abs(i-j))+1):
        M=ive(n,g)*e
        u,V=np.linalg.eigh(M)
        assert u.min()>-1e-13
        F=(V*np.sqrt(np.maximum(u,0)))@V.T
        bases.append(np.kron(F,F))
    A=np.array(bases)[abs(i-j)]*np.sqrt(flux)[:,None,None]
    l=np.log(w)-(m*m+2*h-alpha)*x
    r=np.exp(l[:,None]+l+2*g).ravel()
    z=g.ravel()
    if free:z*=2
    G=ive(np.arange(2*K+3)[:,None],z)
    di=i[:,None]-i;dj=j[:,None]-j
    def angles(a,b):
        M=G[abs(di-a)]
        if not free:M*=G[abs(dj-b)]
        return M*r
    f=len(i);u=R*R;size=f*u
    # A is a symmetric square root of radial and electric factors.
    T=np.empty((f,u,f,u))
    U=angles(0,0)
    for k in range(f):
        T[k]=np.transpose((A[k][None,:,:]*U[k,:,None,:])@A,(1,0,2))
    assert np.max(abs(T.reshape(size,size)-T.reshape(size,size).T))<1.e-11
    del U
    lam,V=eigh(T.reshape(size,size).T,overwrite_a=True,driver='evd',check_finite=False)
    del T
    assert lam.min()/lam[-1]>-2e-12
    lam=lam[::-1];V=V[:,::-1]
    good=np.count_nonzero(lam>lam[0]*np.exp(-cut))
    E=np.log(lam[0]/lam[:good])
    t=np.sum(E<9.)
    Y=A@V[:,:good].reshape(f,u,good)
    Y/=np.sqrt(lam[:good])
    def insert(a,b):
        Z=angles(a,b).transpose(2,0,1)@Y[:,:,:t].transpose(1,0,2)
        return Y.reshape(size,good).T@Z.transpose(1,0,2).reshape(size,t)
    assert abs(insert(0,0)[:t]-np.eye(t)).max()<1e-9
    print('size,retained,start,loglam0,gap',size,good,t,fmt(np.log(lam[0]),E[1]))
    p={}
    for period in [4,8,12,16]:
        wgt=np.exp(-period*E[:t]);wgt/=wgt.sum()
        p[period]=wgt
        e=wgt@E[:t]
        entropy=-wgt@np.log(wgt)
        heatcap=period**2*(wgt@(E[:t]-e)**2)
        print('state period E S Cv beta_gap',period,fmt(e,entropy,heatcap,period*E[1]))
    for q in [1,2]:
        A=insert(q,0)
        B=A if free else insert(0,-q)
        G0=np.diag(insert(0,0) if free else insert(q,q))
        for period in [4,8,12,16]:
            w=p[period]
            z=G0@w
            assert z>-1e-8 and z<1+1e-8
            leak=1-(A*A).sum(0)@w
            assert leak>=-1e-8
            assert abs((A*A-B*B).sum(0)@w)<1.e-7
            dE=E[:,None]-E[:t]
            work=w@((A*A*dE).sum(0))
            C=[]
            for tau in [0,1,4,8]:
                v=np.exp(-1j*tau*dE)*A*B
                C.append(v.sum(0)@w)
            assert abs(z-C[0])<=leak+1.e-7
            print('probe period q W leak retainedWork Re0 Re1 Im1 Re4 Im4 Re8 Im8',period,q,fmt(z,leak,work,C[0].real,*[x for y in C[1:] for x in (y.real,y.imag)]))
            if period in (8,12):
                amp=np.sqrt(.75)/(1+dE*dE)
                S=(amp*A)**2
                eff=S.sum(0)@w
                W=(S*dE).sum(0)@w
                assert 0<eff<.7500001 and abs(W)<.245
                assert abs(((amp*B)**2).sum(0)@w-eff)<1e-8
                # Unknown norm in omitted higher states, weighted by the filter.
                missing=(1-(A*A).sum(0))
                if abs(missing@w-leak)>1.e-9:raise ValueError()
                # This bound assumes all missing support lies above the cut.
                # Compression of the flux basis is a separate error.
                tail=.75*max(0,leak)/(1+(cut-9)**2)**2
                print('limited q acceptance work restrictedTail',q,fmt(eff,W,tail))
                for delay in [0,1,4,8]:
                    raw=(np.exp(-1j*delay*dE)*A*B*amp**2).sum(0)@w
                    v=abs(raw)/eff
                    av=np.exp(-4/16);bv=np.exp(-(4+delay)/16)
                    surv=(av+bv)*eff/2
                    mod=np.sqrt(av*bv)*np.exp(-delay/4)*abs(raw)
                    assert 0<=mod<=surv+1e-8
                    print('filtered q delay V gap loss conditional incident',q,delay,fmt(v,2*np.arctanh(min(v,1)) if v<1-1.e-10 else np.inf,1-surv,mod/surv,mod))
                for delay,c in zip([0,1,4,8],C):
                    v=abs(c) if delay else z
                    av=np.exp(-4/16);bv=np.exp(-(4+delay)/16)
                    surv=(av+bv)/2
                    mod=np.sqrt(av*bv)*np.exp(-delay/4)*v
                    assert 0<=mod<=surv+1e-8
                    print('echo q delay V gap loss conditional incident',q,delay,fmt(v,2*np.arctanh(min(v,1)) if v<1-1.e-10 else np.inf,1-surv,mod/surv,mod))
if __name__=='__main__':
    if len(sys.argv)>1:calc(bool(int(sys.argv[1])),int(sys.argv[2]),int(sys.argv[3]),*map(float,sys.argv[4:]))
