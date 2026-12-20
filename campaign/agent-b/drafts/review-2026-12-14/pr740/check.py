import mpmath as mp
mp.mp.dps=30
print("== 1. A's normalised causal volume G_K against a direct de Sitter diamond integral (planar slicing, eta<0, a=-1/(H eta))")
def G(x,K): return 2*(-mp.log(1-K*x)-K*x)/K**2
for H,tau in [(0.8,0.6),(0.8,1.5),(2.0,1.0),(0.3,3.0)]:
    K=H**2/4; e1=-1; e2=e1*mp.e**(-H*tau)   # proper time tau along r=0 from eta1 to eta2
    mid=(e1+e2)/2
    f=lambda e,rho: 4*mp.pi/3*rho**3/(H*e)**4
    V=mp.quad(lambda e:f(e,e-e1),[e1,mid])+mp.quad(lambda e:f(e,e2-e),[mid,e2])
    x=mp.tanh(H*tau/2)**2/K
    print(" H=%.1f tau=%.1f: 24V/pi = %s, G_K(x) with x=tanh^2(H tau/2)/K = %s"%(H,tau,mp.nstr(24*V/mp.pi,12),mp.nstr(G(x,K),12)))
print(" flat limit K->0: G -> x^2 = tau^4 (pi tau^4/24 normalisation)")
print("== 2. The two-universe thermal ratios are Gibbons-Hawking Boltzmann factors exp(-2 pi E/H), H = 2 sqrt(K)")
for K,r in [(0.014589,0.00551),(0.153369,0.20101)]:
    H=2*mp.sqrt(K); E=-H*mp.log(r)/(2*mp.pi)
    print(" K=%s: H=%s, implied gap E = %s"%(K,mp.nstr(H,6),mp.nstr(E,5)))
print(" ratio of the two factors:",mp.nstr(mp.mpf('0.20101')/mp.mpf('0.00551'),4))
print("== 3. Gibbons-Hawking temperature of our universe: T = hbar H /(2 pi k_B)")
H0=67.4e3/3.0857e22; hbar=1.054571817e-34; kB=1.380649e-23
TdS=hbar*H0*mp.sqrt(0.685)/(2*mp.pi*kB)
print(" with H_Lambda = H0 sqrt(Omega_L): T = %s K"%mp.nstr(TdS,3))
