# Agent B independent checks for LAW-0182 and its joint supplement (PR #399)
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.special import i0, i1
def a_of(m): return 8*np.arcsinh(m/2)
def bface(m): return 1/(np.cosh(a_of(m))-1)
mob=.0422909
print("== 1. One renormalization factor for force and phase ==")
inv_quad=4*np.pi*(bface(.10652)+mob); inv_meas=53.55; Z=inv_quad/inv_meas
print("quadratic 1/alpha at .10652 = %.3f, measured 53.55 +- 1.86, Z = %.4f (range %.3f..%.3f)"%(inv_quad,Z,inv_quad/55.41,inv_quad/51.69))
print("flux-twist 54.93 gives Z = %.4f"%(inv_quad/54.93))
for name,bc in [("Wilson beta_c 1.0111",1.0111),("Villain beta_c .646",.646)]:
    for z in [inv_quad/55.41,Z,inv_quad/51.69]:
        f=lambda m: (bface(m)+mob)/z-bc
        print("  %s, Z=%.3f -> stiffness lost at square mass %.4f"%(name,z,brentq(f,.05,1.)))
print("A: stiffness resolved at .20, lost by .23")
# bracket: first-character (n=1 Fourier) matching to Villain
for m in [.1,.10652]:
    a=a_of(m); bV=1/(2*a); 
    bW=brentq(lambda b: i1(b)/i0(b)-np.exp(-a),.01,200)
    print("m=%.5f: variance-matched beta %.3f (1/alpha %.1f); first-character Villain beta %.3f (1/alpha %.1f), Wilson %.3f; measured beta %.3f"%(m,bface(m),4*np.pi*bface(m),bV,4*np.pi*bV,bW,inv_meas/(4*np.pi)))
target=137.036*Z/(4*np.pi)-mob
mt=brentq(lambda m: bface(m)-target,.01,.5)
print("if Z stays %.3f, measured 1/alpha = 137.036 needs beta_face %.3f, square mass %.5f"%(Z,target,mt))
print("\n== 2. The two spectral models against free lattice kinematics ==")
Ec0,Eca,Ecd=.7721904,1.0936247,1.3056365
k=2*np.pi/6
Ega=2*np.arcsinh(np.sin(k/2)); Egd=2*np.arcsinh(np.sqrt(2)*np.sin(k/2))
print("free compact photon sinh(E/2)=|sin(k/2)|: axial %.6f diagonal %.6f"%(Ega,Egd))
print("Model B field thresholds .960289 / 1.305484 -> differ from free photon by %.4f / %.4f"%(.960289-Ega,1.305484-Egd))
print("rest-subtracted charge: axial %.6f diagonal %.6f"%(np.sqrt(Eca**2-Ec0**2),np.sqrt(Ecd**2-Ec0**2)))
print("Model A field thresholds .774427 / 1.052810")
print("R with free photon: axial %.6f diagonal %.6f ; Model B R = .806452 = 25/31? %.6f"%(np.sqrt(Eca**2-Ec0**2)/Ega,np.sqrt(Ecd**2-Ec0**2)/Egd,25/31))
print("\n== 3. Coupled speed flow: photon induced by carriers, carriers dressed by exchange ==")
# Photon: action a_E E^2 - a_B B^2 (Euclidean sign aside); a field of speed c contributes (1/c, c).
# Carrier loop with speed v induces L*(1/v, v); bare/square part (1/(g2 c0), c0/g2).
def cphot(L,v,c0,g2): aE=1/(g2*c0)+L/v; aB=c0/g2+L*v; return np.sqrt(aB/aE)
for L in [0,1,10,100]:
    print("  L=%5.1f  photon speed with carriers v=.806, squares c0=1, g2=1: %.4f"%(L,cphot(L,.806,1,1)))
print("  fixed carrier speed: photon -> carrier speed as L grows (A's leading log), but the carrier also runs:")
# Anber-Donoghue Yukawa one-loop (PRD 83, 105027): beta(a), a=c_b/c_f
def beta_a(a,g2,cb=1,cf=1): return g2/(48*np.pi**2)*(a-1)*(8*a+6*(1+a)**3)/(cb*cf**2*(1+a)**2)
for label,g2 in [("alpha=1/137 (g^2=4pi alpha)",4*np.pi/137.036),("strong g^2=4",4.),("A's induced 1/alpha=53.55",4*np.pi/53.55)]:
    # e-folds of scale to shrink a-1 from .19 to .019, coupling held fixed (optimistic)
    sol=solve_ivp(lambda t,y:[-beta_a(y[0],g2)],[0,1e6],[1/.806452],events=lambda t,y:y[0]-1-.1*(1/.806452-1),rtol=1e-10)
    print("  %-30s split 24%% -> 2.4%% after %.0f e-folds of scale (factor e^%.0f)"%(label,sol.t_events[0][0],sol.t_events[0][0]))
# with running 4D abelian coupling g2(l)=g20/(1+b g20 l): attraction integrates to a log-log
g20=4*np.pi/137.036; b=1/(6*np.pi**2)*4*np.pi  # illustrative one-species running in g2 units
def rhs(t,y): g2=g20/(1+b*g20*t/(4*np.pi)); return [-beta_a(y[0],g2)]
sol=solve_ivp(rhs,[0,1e8],[1/.806452],t_eval=[1e2,1e4,1e6,1e8],rtol=1e-10)
print("  running coupling, a-1 after 1e2,1e4,1e6,1e8 e-folds:",np.round(sol.y[0]-1,5))

