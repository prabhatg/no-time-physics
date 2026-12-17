# Agent B independent checks of LAW-0240 (#519)
import numpy as np, mpmath as mp
rng=np.random.default_rng(240)
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex); I2=np.eye(2)
k=np.kron
# 1. two-spin ground state and spectrum
J,h=4,1.5
H=-J*k(X,X)-h*(k(Z,I2)+k(I2,Z))
w,V=np.linalg.eigh(H); Om=V[:,0]*np.sign(V[0,0])
print("1a spectrum", np.round(w,10), " ground", np.round(Om*np.sqrt(5),10))
rho1=np.einsum('ij,kj->ik',Om.reshape(2,2),Om.reshape(2,2).conj())
print("1b reduced Bloch z r =", np.real(np.trace(rho1@Z)).round(10))
def Emin(I):
    r=.6; ww=I/r**2; l=np.sqrt(1-ww); return 41/10-np.sqrt(73/4-(12/5-6*l/5)**2)
print("1c E_min(.2304) =", round(Emin(.2304),6), " bound 4DE/Delta with D=9/16:", round(4*9/16*Emin(.2304),6), ">= .2304")
# 1d adversarial random local instruments on spin 1 (n outcomes, random Kraus, Stinespring from random isometry)
E0=w[0]
def U1(t): return k(np.cos(t/2)*I2-1j*np.sin(t/2)*Y,I2)
worst=1e9; n_ok=0; N=20000
for trial in range(N):
    n=rng.integers(2,5)
    A=rng.normal(size=(2*n,2))+1j*rng.normal(size=(2*n,2)); Q,_=np.linalg.qr(A)  # isometry 2 -> 2n
    Ks=[Q[2*j:2*j+2,:] for j in range(n)]
    psi=Om; dpsi=(-1j/2)*k(Y,I2)@Om
    E=0; Fi=0
    for K in Ks:
        KK=k(K,I2); a=KK@psi; da=KK@dpsi
        p=np.vdot(a,a).real; dp=2*np.vdot(a,da).real
        E+=np.vdot(a,H@a).real
        if p>1e-14: Fi+=dp**2/p
    E-=E0
    if Fi<=.36: 
        worst=min(worst,E-Emin(Fi)); n_ok+=1
print("1d", n_ok, "random instruments: min(E - E_min(I)) =", f"{worst:.3e}", "(>= 0 means none beats A's optimum)")
# 2. Bell sharpness: E = Delta sin^2 t, I = sin^2 2t, D = 1 -> Delta I/(4 D E) -> 1
for t in [.1,.01,.001]: print("2  t=%g ratio %.8f"%(t,np.sin(2*t)**2/(4*np.sin(t)**2)))
# 3. heating transport factor F at Q=m and the nu bound
mp.mp.dps=30
def Ea(a): return mp.sqrt(mp.mpf('.315')/a**3+mp.mpf('.000092')/a**4+mp.mpf('.684908'))
def F(Qm):
    inner=lambda a: mp.quad(lambda u: 3*u**2*mp.sqrt((1+a**2*u**2*Qm**2)/(1+u**2*Qm**2)),[0,1])
    return mp.quad(lambda a: a**2/Ea(a)*inner(a),[mp.mpf(1)/1000001,mp.mpf('1e-3'),mp.mpf('.1'),1])
H0=mp.mpf('67.4')*1000/mp.mpf('3.0856775814913673e22')*mp.mpf('6.582119569e-16')  # eV
MP=mp.mpf('2.435e27'); m=mp.mpf('.02'); K=3*MP**2*m**2/8
rhoc=3*MP**2*H0**2
for Qm in [1,10,50]:
    Fv=F(Qm); P=m**2*(Qm*m)**3/(48*mp.pi**2); nu=rhoc*H0/(P*Fv)
    print("3  Q/m=%s F=%s nu<=%s R^(1/4)=%s keV"%(Qm,mp.nstr(Fv,6),mp.nstr(nu,4),mp.nstr((nu*K)**0.25/1e3,4)))
print("3  fraction of Planck four-density at Q=m:", mp.nstr(rhoc*H0/(m**5/(48*mp.pi**2)*F(1))*K/MP**4,3))
# 4. deuteron from effective-range theory: 1/a = kappa - r kappa^2/2 ; B = hbar^2 kappa^2 / (2 mu)
hc=mp.mpf('197.32698046'); mn=mp.mpf('939.56542194'); mpr=mp.mpf('938.27208943'); mu=mn*mpr/(mn+mpr)
for a,r in [(mp.mpf('5.419'),0),(mp.mpf('5.419'),mp.mpf('1.753'))]:
    kap=mp.findroot(lambda x: x-r*x**2/2-1/a, mp.mpf('.2'))
    print("4  a=%s fm r=%s fm: B=%s MeV"%(a,r,mp.nstr((hc*kap)**2/(2*mu),6)))
# 5. gravity-only deuteron ceiling E >= -mu (4 alpha/3)^2 / 2, alpha = m_n m_p /(8 pi M^2)
Mr=mp.mpf('2.435e21'); al=mn*mpr/(8*mp.pi*Mr**2)
print("5  gravity-only deuteron ceiling:", mp.nstr(mu*(4*al/3)**2/2,6), "MeV (A: 1.46044e-74)")
# 6. Agent B: horizon record budget. Landauer: N <= S/ln2 with S = 8 pi^2 M^2/H^2 (reduced M);
#    Hubble four-volume 4 pi/(3 H^4). Erasure at T = H/(2 pi): T S per Hubble volume = 3 M^2 H^2 exactly.
Ms,Hs=mp.mpf('2.435e27'),H0
S=8*mp.pi**2*Ms**2/Hs**2; V4=4*mp.pi/(3*Hs**4)
dens=S/mp.log(2)/V4
print("6a horizon entropy S =", mp.nstr(S,4), "; record density <= S/(ln2 V4) =", mp.nstr(dens,4), "eV^4 = (", mp.nstr(dens**0.25*1e3,3), "meV)^4 =", mp.nstr(dens/rhoc,4), "rho_crit")
T=Hs/(2*mp.pi); Vh=4*mp.pi/(3*Hs**3)
print("6b T S / V_H over 3 M^2 H^2 =", mp.nstr(T*S/Vh/(3*Ms**2*Hs**2),12))
print("6c LAW-0240 cap (72.58 keV)^4 over the horizon cap:", mp.nstr((mp.mpf('72.58e3'))**4/dens,4))
