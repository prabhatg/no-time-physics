"""SI, two-sided delta covariance, spatial angular wave numbers."""
from math import pi, log, sqrt, exp, sin, erf
import numpy as np
from scipy.integrate import quad
from scipy.special import sici
G=6.67430e-11
h=1.054571817e-34
c=299792458
u=1.66053906660e-27
L=sqrt(4*log(3)*G*h/c**3)
tau=L/c
r=3*log(3)/pi
f=(r+1/r)/2
S=h*r/2
K=5e11
def heat(k):return f*G*h*k**3/(3*pi)
def gauss(R):return f*G*h/(4*sqrt(pi)*R**3)
def gamma(m,d,k=K):return 2*f*G*m*m*k/(pi*h)*(1-sici(k*d)[0]/(k*d)) if d else 0.
def temp(m):return h*h*K*K/(2*m)
def auto(M,m):
    # per-axis momentum-variance rate of an incoherent collection of nuclei
    return (2/3)*M*m*heat(K)
def cross(M,m,d):return 2*f*h*G*M*m/d**3
def show(label,*v):print(label,*('%.12g'%x for x in v))
if __name__=='__main__':
    show('L_m time_s r S_Js f',L,tau,r,S,f)
    assert abs(3*L**4/c/(2*(L*sqrt(4*pi*G)/c**2)**2)/S-1)<1e-13
    show('fraction_above_minimum',f-1)
    show('one_axis_cycle_f',.5*(3*r+1/(3*r)))
    show('heat_pWkg recovered_90pct_999fraction',heat(K)*1e12,heat(K)*1e12*.90*.999)
    show('shell_half_to_K',1e12*(heat(K)-heat(K/2)))
    show('recoil_eV_Hz_Cu',temp(63.546*u)/1.602176634e-19,temp(63.546*u)/(2*pi*h))
    for budget in (10,15):
        show('pWkg_Klimit_Rmin_eta',budget,K*(budget*1e-12/(heat(K)*.9*.999))**(1/3),
             (gauss(1)*.9*.999/(budget*1e-12))**(1/3),budget*1e-12/heat(K))
    show('gaussian_equiv_R',(gauss(1)/heat(K))**(1/3))
    for m,d in ((133*u,1.9e-6),(197*u,1e-9),(1e-18,1e-7)):
        show('point_mass_kg_distance_m_Gamma_s-1',m,d,gamma(m,d))
    for R in (1e-12,1e-9):
        # p-space integral using x=kR, and direct spherical integration
        check=G*h*f/(pi*R**3)*quad(lambda x:x*x*exp(-x*x),0,15)[0]
        assert abs(check/gauss(R)-1)<1e-12
    # exact ternary overlap and conditional kick. v is space-time volume in hbar=1 units
    a,b=.7,-.4
    z=np.array([-1.,0.,1.])
    for kappa in (.1,.01,.001):
        v=r*kappa**2/3
        y=1.5*z/kappa
        p=lambda a:(1+kappa*a*z)/3
        F=np.sum(np.sqrt(p(a)*p(b))*np.exp(1j*v*y*(a-b)))
        A=np.log(F)/v
        target=1j*(a*a-b*b)/2-f*(a-b)**2/2
        assert abs(A-target)<kappa**2
        show('weak_step_scale_error',kappa,abs(A-target))
    # PSD, trace and entanglement under exact finite branch evolution
    def evolve(overlap,t):
        bits=np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
        gram=bits@np.array([[1,overlap],[overlap,1]])@bits.T
        d=gram.diagonal()
        rho=np.exp(.5j*t*(d[:,None]-d)-.5*t*f*(d[:,None]+d-2*gram))/4
        assert abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho)[0]>-1e-11
        return np.linalg.eigvalsh(rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))[0]
    show('PPT_threshold',f/sqrt(1+f*f))
    for q in (0,.5,.9,exp(-.1)):
        e=evolve(q,.01)
        if q>=.9: assert e<0
        else: assert e>=-1e-12
        show('field_overlap_minPT_at_0.01',q,e)
    # low-frequency continuum cross force spectrum on two separated spheres
    show('two_1kg_10cm_transverse_longitudinal_N2Hz',cross(1,1,.1),-2*cross(1,1,.1))
    show('one_kg_10cm_mean_force_N',G/.1**2)
