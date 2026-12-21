"""Radial modular generators on free Weyl and Maxwell balls, 3+1 dimensions."""
from math import pi
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, cholesky
from scipy.special import entr, expit
from scipy.optimize import brentq


def eig(d, h):
    return eigh_tridiagonal(d, h, lapack_driver="stevd")


def span(n, M, k, weyl):
    """One radial channel, degeneracy counted below. Return S, <H_f>-E0, gaps."""
    r = np.arange(1., M+1)
    R = n+.5
    f = lambda x: (R*R-x*x)/(2*R)
    F = f(r[:n])
    if weyl:
        # Complex staggered fermion. Half fill negative one-particle energies.
        a = (-1.)**r * k/r
        e, U = eig(a, np.full(M-1, .5))
        assert e[M//2-1] < 0 < e[M//2]
        C = U[:n,:M//2] @ U[:n,:M//2].T
        v = eigvalsh(C)
        assert min(v) >= -1.e-11 and max(v) <= 1+1.e-11
        v = np.clip(v, 0., 1.)
        S = np.sum(entr(v)+entr(1-v))
        p, h = a[:n]*F, .5*f(r[:n-1]+.5)
        b, W = eig(p, h)
        work = np.dot(p, C.diagonal())+2*np.dot(h,C.diagonal(1))
        E = work-b[b<0].sum()
        prob = np.diag(W.T @ C @ W)
        assert abs(E-np.dot(b,prob-(b<0))) < 1.e-8
        return S, E, np.abs(b)
    # One Maxwell polarization per channel, canonical radial variables.
    v = k*(k+1)/r**2
    d, U = eig(2+v, -np.ones(M-1))
    assert d.min()>0
    Q = U[:n]/np.sqrt(2)
    P, X = (Q*np.sqrt(d))@Q.T, (Q/np.sqrt(d))@Q.T
    L = cholesky(P,lower=True)
    occ = np.sqrt(eigvalsh(L.T @ X @ L))-.5
    assert occ.min() > -2.e-10
    occ = np.maximum(occ, 0.)
    S = np.sum(entr(occ)-entr(occ+1))
    diag = v[:n]*F+f(r[:n]-.5)+f(r[:n]+.5)
    h = -f(r[:n-1]+.5)
    d,_ = eig(F*diag,h*np.sqrt(F[:-1]*F[1:]))
    assert d.min()>0
    e = np.sqrt(d)
    E = .5*(F@P.diagonal()+diag@X.diagonal()+2*h@X.diagonal(1)-e.sum())
    return S, E, e


def score(data, weyl):
    s, E, eps = zip(*data)
    g = 2*np.arange(1,len(s)+1)
    if not weyl:g=2*(g+1)
    S, U = g@np.array(s), g@np.array(E)
    assert U > 0
    e = np.array(eps)
    def stats(beta):
        p = np.exp(-beta*e)
        if weyl:
            lz, t = np.log1p(p), expit(-beta*e)
        else:
            lz, t = -np.log1p(-p), p/(1-p)
        D = beta*U+g@lz.sum(1)-S
        grad = U-g@(e*t).sum(1)
        return D, grad
    b = brentq(lambda beta:stats(beta)[1], 1.e-3, 1.e4)
    d, grad = stats(b)
    d0 = stats(2*pi)[0]
    half = stats(pi)[0]
    assert d>=-1.e-7 and abs(grad)<1.e-8 and d<=min(d0,half)+1.e-8
    return S,b/(2*pi),d,d0,half


def run(n,wall,weyl):
    data=[span(n,wall*n,k,weyl) for k in range(1,n+1)]
    for l in [1,n//4,n]:
        S,b,d,d0,half = score(data[:l],weyl)
        print("Weyl" if weyl else "Maxwell", n,wall,l,
              "%.6f %.7f %.8f %.8f %.8f"%(S,b,d,d0,half))
        if n==64 and l==1:
            print("low-channel forecast",d0<half,abs(b-1)<.02)


if __name__=='__main__':
    print("field n wall/n kmax S beta/(2pi) Dmin D2pi Dpi")
    for is_spinor in [True,False]:
        for n in [8,16,32,64]:run(n,8,is_spinor)
        for wall in [4,16]:run(16,wall,is_spinor)


def checks():
    # Centered two-component derivative splits into two staggered sectors.
    M,n,k=64,8,1
    i=np.arange(1,M+1)
    r=n+.5
    f=lambda z:np.maximum(0,(r*r-z*z)/(2*r))
    inv=(i%2)*M+i-1
    other=(1-i%2)*M+i-1
    for weighted in [False,True]:
        diag=k/i*(f(i) if weighted else 1)
        bond=.5*(f(i[:-1]+.5) if weighted else np.ones(M-1))
        t=np.diag(bond,1)
        h=np.block([[np.diag(diag), t-t.T],[t.T-t,-np.diag(diag)]])
        assert not h[np.ix_(inv,other)].any()
        for which,sgn in [(inv,1),(other,-1)]:
            block=h[np.ix_(which,which)]
            assert np.array_equal(block.diagonal(),sgn*(-1)**i*diag)
            assert np.array_equal(np.abs(block.diagonal(1)),bond)
    print("staggered block test passed")
    # Direct sum over two flux bins. lambda multiplies each sector trace.
    p=np.array([.25,.75])
    for q in (.2,.8):
        u=np.array([[.7,.3],[.3,.7]])*np.array([q,1-q])[:,None]
        v=np.array([[.8,.2],[.4,.6]])*p[:,None]
        for w in [np.ones((2,1)),np.array([[1.],[2.]])]:
            rho=v/w
            k=-np.log(rho)
            entropy=(w*rho*k).sum()
            relative=(u*(np.log(u/w)+k)).sum()
            assert abs(relative-(u*np.log(u/v)).sum()) < 1.e-12
            assert np.allclose(k[:,0]-k[:,1],np.log(v[:,1]/v[:,0]))
            print("flux q,trace ratio,S(v),D(u||v)",q,w[1,0],"%.8f %.8f"%(entropy,relative))


if __name__=='__main__': checks()
