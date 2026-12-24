"""Golden-rule neutron disappearance in a specified finite unpolarized ball.
Dimensionless energies, box-discretized radial continuum. Plane neutron at rest.
"""
from cold import *
from scipy.special import spherical_jn
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import cumulative_trapezoid
def profile():
    q,energy,w,sol=old(1277.456)
    half=brentq(lambda t:sol.sol(t)[0]-sol.sol(.001)[0]/sqrt(2),.01,20)
    return energy,w,sol,half
def bins(L,h,lmax,W,sol,free=False):
    n=round(L/h)
    x=h*np.arange(1,n)
    f=sol.sol(x)[0]
    wall=x*f*f/2
    diag=np.full_like(x,2/h**2+1)
    if not free:diag-=f*f
    od=np.full(n-2,-1/h**2)
    cont=trapped=first=0.
    counts=0
    for ell in range(lmax+1):
        val,vec=eigh_tridiagonal(diag+ell*(ell+1)/(x*x),od,select='v',
                                 select_range=(-1.5,W*W),lapack_driver='stebz')
        if not len(val):continue
        assert val[0]>0
        E=np.sqrt(val)
        k=W-E
        bessel=spherical_jn(ell,k[:,None]*x[None,:])
        norm=4*pi*(2*ell+1)*h*((vec.T*bessel)@wall)**2
        weights=k*k*norm/(8*pi*E)
        if ell==0:first=weights[0]
        trapped+=sum(weights[E<1])
        counts+=np.sum(E<1)*(2*ell+1)
        cont+=sum(weights[E>=1])
    return np.array([trapped+cont,trapped,cont,first,counts])
def continuum(W,sol):
    # Independent plane-wave check. Fourier transform of f^2/2, integrated over angle.
    x=np.linspace(0,30,3001)
    f=sol.sol(x)[0]
    q=np.linspace(0,W,2001)
    F=4*pi*simpson((x*x*f*f/2)*np.sinc(q[:,None]*x/pi),x=x,axis=1)
    G=cumulative_trapezoid(q*F**2,q,initial=0)
    p=np.linspace(0,sqrt(W*W-1),5001)
    E=np.sqrt(1+p*p)
    k=W-E
    z=np.interp(p+k,q,G)-np.interp(abs(p-k),q,G)
    return simpson(p*k*z/E,x=p)/(32*pi**3)
if __name__=='__main__':
    e,w,sol,half=profile()
    out('0465 Q avg freq half',1277.456,e,w,half)
    # m_n / mu = 2.4, fixed design point, large v/mu
    W=2.4+2*w
    out('dimensionless release W',W)
    out('L dr lmax; total bound continuum lowest bound_degeneracy')
    for L,h,l in [(30,.06,35),(40,.04,45),(50,.025,55)]:
        v=bins(L,h,l,W,sol)
        out(L,h,l,*v)
        if L==40:medium=v
    assert abs(v[0]/medium[0]-1)<.01
    plane=continuum(W,sol)
    check=bins(40,.04,45,W,sol,True)[0]
    out('free Fourier vs box',plane,check)
    assert abs(check/plane-1)<.01
