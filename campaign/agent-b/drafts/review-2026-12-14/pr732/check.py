import numpy as np, mpmath as mp
print("== 1. A's counterexample to my two-grid claim: one line at M=a+b+c vs three at a+b-c, a-b+c, -a+b+c, each D=1/M")
a,b,c=1,1/np.sqrt(2),0.5; M=a+b+c
G1=lambda t: np.sin(M*t)/M
G3=lambda t: sum(np.sin(w*t) for w in [a+b-c,a-b+c,-a+b+c])/M
n=np.arange(1,2001)
print(" max diff on grid n*pi:",abs(G1(n*np.pi)-G3(n*np.pi)).max(),"; on grid n*pi*sqrt2:",abs(G1(n*np.pi*np.sqrt(2))-G3(n*np.pi*np.sqrt(2))).max())
print(" identity G1-G3 = -4 sin(at)sin(bt)sin(ct)/M at t=0.37:",G1(.37)-G3(.37),-4*np.sin(a*.37)*np.sin(b*.37)*np.sin(c*.37)/M)
print(" vacuum X = (1/2) sum D: single",0.5/M,"triple",1.5/M,"ratio",3.0)
print(" mixed delay pi(sqrt2-1):",G1(np.pi*(np.sqrt(2)-1))-G3(np.pi*(np.sqrt(2)-1)))
print("== 2. Past-cone arrivals in de Sitter: physical radius at emission r = (eta0-eta)/(-H eta) -> 1/H, cone measure kappa r dr")
H=mp.mpf(1)
for mH in [0.1,0.3]:
    m=mH*H; kappa=m**2/6
    EN=kappa*mp.quad(lambda r:r,[0,1/H])
    print(" m/H=%.1f: E[N] = kappa/(2H^2) = %s (A: %s), P(none) = %s"%(mH,mp.nstr(EN,6),mp.nstr(mp.mpf(mH)**2/12,6),mp.nstr(mp.e**(-EN),6)))
print("== 3. Backreaction scale: conformal scalar in de Sitter, rho = H^4/(960 pi^2) vs Einstein 3 M_P^2 H^2")
H=6e9; MP=2.435e18
print(" ratio H^2/(2880 pi^2 M_P^2) = %.3g (A, xi=1/6: 1.91e-22)"%(H**2/(2880*np.pi**2*MP**2)))
print(" H needed for ratio 1 with one field: %.0f M_P; with N fields at H=6e9 GeV need N ~ %.2g"%(np.sqrt(2880)*np.pi,2880*np.pi**2*MP**2/H**2))
print("== 4. Closure test C - B A^-1 B >= 0 is a Hankel (Gram) moment condition: A=<f,f>, B=<f,Kf>, C=<f,K^2 f>")
rng=np.random.default_rng(345)
for trial in range(3):
    n=6; Q=rng.normal(size=(n,n)); K=Q@Q.T; F=rng.normal(size=(n,2))
    A=F.T@F; B=F.T@K@F; C=F.T@K@K@F
    S=C-B@np.linalg.inv(A)@B
    print(" trial %d: min eig of C - B A^-1 B = %.3e (>= 0)"%(trial,np.linalg.eigvalsh(S).min()))
w,V=np.linalg.eigh(K); F=V[:,:2]
A=F.T@F; B=F.T@K@F; C=F.T@K@K@F
print(" invariant subspace (eigenvectors): max |C - B A^-1 B| = %.1e -> equality"%abs(C-B@np.linalg.inv(A)@B).max())
