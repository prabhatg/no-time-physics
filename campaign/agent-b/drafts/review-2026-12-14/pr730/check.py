import numpy as np, scipy.linalg as la, mpmath as mp
rng=np.random.default_rng(344)
def fn(K,f):
    w,V=la.eigh(K); return (V*f(w))@V.T
print("== 1. Response-to-vacuum bridge on random stable quadratic systems H = p^2/2 + q^T K q/2, impulse response G(t)=sin(sqrt(K)t)/sqrt(K)")
for trial in range(3):
    n=5; A=rng.normal(size=(n,n)); K=A@A.T+0.3*np.eye(n)
    w=np.sqrt(la.eigvalsh(K)); h=0.9*np.pi/w.max()   # band: all Omega h < pi
    G=lambda t: fn(K,lambda e: np.sin(np.sqrt(e)*t)/np.sqrt(e))
    B=G(h); Bh=fn(B,np.sqrt); Bmh=la.inv(Bh)
    C=0.5*Bmh@G(2*h)@Bmh
    X=0.5*Bh@fn(np.eye(n)-C@C,lambda e:e**-0.5)@Bh
    Xvac=fn(K,lambda e:0.5/np.sqrt(e))
    G3=G(2*h)@la.inv(G(h))@G(2*h)-G(h)
    print(" trial %d: max|X - vacuum <qq>| = %.2e ; max|G3 - G2 G1^-1 G2 + G1| = %.2e"%(trial,abs(X-Xvac).max(),abs(G(3*h)-G3).max()))
print(" scalar identity: sin3x = sin x (4cos^2 x - 1), i.e. Chebyshev recursion G_{k+1} = 2C' G_k - G_{k-1}")
print("== 2. Aliasing: sampling at h only sees cos(Omega h); Omega and 2pi/h - Omega share C but B changes sign")
h=1.0
for Om in [1.0, 2*np.pi-1.0]:
    print(" Omega=%.4f: C = cos(Omega h) = %.6f, G1 = %.6f, vacuum <q^2> = %.6f"%(Om,np.cos(Om*h),np.sin(Om*h)/Om,0.5/Om))
print(" incommensurate second interval h' = h*sqrt(2): cos values differ ->",round(np.cos(1.0*np.sqrt(2)),6),round(np.cos((2*np.pi-1.0)*np.sqrt(2)),6))
print("== 3. Dark-matter solutions -> nonlocality length l_k = sqrt6 hbar c / m and tensor ratio r = 2 H^2/(pi^2 A_s M_P^2)")
hbarc=1.973269804e-16; As=2.1e-9; MP=2.435e18
for m,H in [(6.03e8,6.03e9),(6.72e8,2.24e9)]:
    lk=np.sqrt(6)*hbarc/m; r=2*H**2/(np.pi**2*As*MP**2)
    print(" m=%.3g GeV, H=%.3g GeV: l_k = %.3g m, r = %.2g"%(m,H,lk,r))
