"""Direct compressed D^2 heat trace on a periodic wave in infinite volume."""
import numpy as np
from scipy.special import iv, dawsn
from scipy.linalg import eigvalsh
from math import ceil,pi,sqrt,fsum
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss

# spin matrices -i gamma_4 gamma_i for i=1,2 admit two equivalent copies
# of sigma_x, sigma_z. The spin trace per component uses half the 2x2 trace.
def trace(q,angle,epsilon,fine,spin=True):
    nh=8 if fine else 6
    p,g=hermgauss(nh)
    # For a nonconstant wave, each sign flip acts by spin conjugation
    # and possibly half-period translation in the rotated case.
    if not q:g=g/sqrt(pi)
    else:p,g=p[nh//2:],2*g[nh//2:]/sqrt(pi)
    def rotate(a,b):
        if angle==0:return a,b
        return (a+b)/sqrt(2),(b-a)/sqrt(2)
    sectors=[(*rotate(a,b),wa*wb) for a,wa in zip(p,g) for b,wb in zip(p,g)]
    if q==0:
        # constant anisotropic metric, no reciprocal lattice splitting
        return fsum(ww*np.exp(-a*a*np.expm1(-epsilon)-b*b*np.expm1(epsilon))
                    for a,b,ww in sectors)
    # quasimomentum integral over [-q/2,q/2], even in quasimomentum
    ng=(18+4*ceil(q)) if fine else (12+2*ceil(q))
    l,w=leggauss(ng)
    l,w=q*l[ng//2:]/2,q*w[ng//2:]/sqrt(pi)
    k=ceil((7 if fine else 6)/q)+(3 if fine else 2)
    n=np.arange(-k,k+1)
    diff=n[:,None]-n[None,:]
    V1=iv(abs(diff),-epsilon)
    V2=iv(abs(diff),epsilon)
    # derivative of exp(±epsilon cos(q x4)/2)
    X=1j*q*diff*iv(abs(diff),-epsilon/2)*int(spin)
    Z=1j*q*diff*iv(abs(diff),epsilon/2)*int(spin)
    contributions=[]
    for a,b,ww in sectors:
        H=a*a*V1+b*b*V2
        B=np.block([[H+b*Z,a*X],[a*X,H-b*Z]])
        assert np.allclose(B,B.conj().T,atol=1e-13,rtol=0)
        for r,w0 in zip(l,w):
            M=B.copy()
            M.flat[::len(M)+1]+=np.tile((r+q*n)**2,2)
            vals=eigvalsh(M,check_finite=False)
            contributions.append(.5*ww*w0*fsum(np.exp((a*a+b*b)-vals)))
    return fsum(contributions)

def estimate(q,angle,fine,spin=True):
    free=trace(q,angle,0,fine,spin)
    assert abs(free-1)<1e-8
    curves=[]
    for t in (.02,.01,.005):
        # the spectrum is even in t by half-period translation,
        # or by swapping the two axes for the constant deformation
        fp=trace(q,angle,t,fine,spin)
        fm=trace(q,angle,-t,fine,spin)
        assert abs(fp-fm)<2e-12
        curves.append(4*(fp+fm-2*free)/(t*t*(.5 if q else 1)))
    limit=[(4*b-a)/3 for a,b in zip(curves,curves[1:])]
    return curves+limit

print('q angle spin formula coarse-fine1 coarse-fine2 fine(.02) fine(.01) fine(.005) extrap1 extrap2')
for q in (0,1,pi/2,2,4,6):
    F=2*dawsn(q/2)/q if q else 1.
    for a in (0,45):
        for spin in ((True,False) if a==0 and q==1 else (True,)):
            target=(4+q*q*spin)*F-4
            c=estimate(q,a,False,spin)
            f=estimate(q,a,True,spin)
            print('%.6f'%q,a,int(spin),*(format(z,'.9f') for z in [target,*c[3:],*f]))
            assert abs(c[-1]-f[-1])<1.e-5
            assert abs(f[-1]-target)<1.e-6
            assert abs(f[-1]-f[-2])<1.e-6
