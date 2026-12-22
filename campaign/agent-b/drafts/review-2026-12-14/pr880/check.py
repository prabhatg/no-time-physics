"""Agent B replay of LAW-0414 (#880). Uses A's data table and A's build() only to get the matrices;
all observables below are computed here from SVDs and determinants."""
import sys, numpy as np
sys.path.insert(0,sys.argv[1])
from data import interp
from transfer import build
MI=513974356.2636227
mu,sd=interp(MI)
T,B,V=build(mu)
print("== 1. Directed pair: currents from SVD")
lu,su,ru=np.linalg.svd(T); ld,sdv,rd=np.linalg.svd(B)
o=np.argsort(su); lu,ru=lu[:,o],ru[o,:].conj().T
o=np.argsort(sdv); ld,rd=ld[:,o],rd[o,:].conj().T
VL=lu.conj().T@ld; VR=ru.conj().T@rd
print(" |VL|\n",np.round(abs(VL),6)); print(" |VR|\n",np.round(abs(VR),6))
print(" max | |VR| - |VL|^T | = %.2e  (reciprocal rule: VR = VL^dagger up to phases)"%abs(abs(VR)-abs(VL).T).max())
print(" |VR_ub|^2/|VL_ub|^2 = %.6f ; |V_td/V_ub|^2 = %.6f"%(abs(VR[0,2])**2/abs(VL[0,2])**2,abs(VL[2,0]/VL[0,2])**2))
print("== 2. Tree strong phase and linear response")
ph=lambda e: np.angle(np.linalg.det(T+e*B)*np.linalg.det(B+e*T))
print(" arg det(T)det(B) = %.2e"%ph(0))
for e in (1e-8,1e-6): print(" e=%g theta/e = %.9f"%(e,ph(e)/e))
print("== 3. EDM bound, Gaussian, no conversion error (cross-check of A's 5.74e-11 / 1.57e-11)")
sig=np.hypot(1.1,.2)*1e-26; C=ph(1e-8)/1e-8
for k in (0.00148,0.0050):
    th=1.645*sig/(k*1e-13); print(" k=%.5f e fm: |theta|<%.3e, |eps|<%.3e"%(k,th,th/C))
print("== 4. Generalised-parity control: B' = T^dagger gives a real determinant product for every real e")
w=max(abs(np.angle(np.linalg.det(T+e*T.conj().T)*np.linalg.det(T.conj().T+e*T))) for e in np.linspace(-.5,.5,1001))
print(" max |arg| over e in [-0.5,0.5] = %.2e  (but U = D is forced, so masses fail: this is why real parity models use two bidoublet vevs)"%w)
print("== 5. Two-phase rival = two real conditions on a real cubic")
P=np.linalg.det(T)
def F(h,k):
    M=V@np.diag(mu[[1,2,4]])@np.diag(np.exp(1j*np.array([h,k,-h-k])))
    Tc=np.diag(mu[[0,3,5]])@V.conj().T
    return Tc,M
from scipy.optimize import fsolve
def g(x):
    Tc,M=F(*x); return [np.trace(np.linalg.solve(Tc,M)).imag,np.trace(np.linalg.solve(M,Tc)).imag]
h,k=fsolve(g,[-.001,-.04],xtol=1e-14); Tc,M=F(h,k)
print(" root h=%.10f k=%.10f (A: -0.0011304508, -0.0394353248)"%(h,k))
print(" det T, det M phases %.1e %.1e ; max |theta| for |e|<=1e-2: %.2e"%(np.angle(np.linalg.det(Tc)),np.angle(np.linalg.det(M)),
      max(abs(np.angle(np.linalg.det(Tc+e*M)*np.linalg.det(M+e*Tc))) for e in np.linspace(-1e-2,1e-2,401))))
print(" => once both mixed traces are real, det(T+eM) is a real cubic in e, so theta vanishes for all real e with no sign change; two phases fix two conditions.")
