import numpy as np
rng=np.random.default_rng(339)
print("== 1. Overlap identity: E exp(-5d^2/16 + i b d/4) over a centred Gaussian (d,b) = (1+5V/8-iT/2+(VB-T^2)/16)^(-1/2)")
for trial in range(4):
    L=rng.normal(size=(2,2)); S=L@L.T*rng.uniform(.2,1.5); V,B,T=S[0,0],S[1,1],S[0,1]
    # exact Gaussian expectation of exp(-x^T Q x/2) with complex symmetric Q
    Q=np.array([[5/8,-1j/4],[-1j/4,0]])
    exact=1/np.sqrt(np.linalg.det(np.eye(2)+Q@S))
    formula=(1+5*V/8-1j*T/2+(V*B-T*T)/16)**-0.5
    x=rng.multivariate_normal([0,0],S,size=400000); mc=np.mean(np.exp(-5*x[:,0]**2/16+1j*x[:,0]*x[:,1]/4))
    print(f" V={V:.3f} B={B:.3f} T={T:.3f}: det form {exact:.6f}  A's formula {formula:.6f}  Monte Carlo {mc:.4f}")
print(" k=0 case (d=b=h): VB-T^2=0, so z^-2 = 1 + 5V/8 - iV/2 = 1 + W - (4/5) i W with W = 5V/8")
print("== 2. Per-order remote RMS against density (A's table)")
rms={4096:1369.74,16384:5478.96,65536:21915.84}
ks=sorted(rms); print(" ratios per 4x density:",[round(rms[b]/rms[a],5) for a,b in zip(ks,ks[1:])]," -> RMS grows linearly with rho at fixed smearing")
print("== 3. Nonlocality scale implied by eps = rho^(-3/4) in 2D (eps = (l/l_k)^2, l = rho^(-1/2) in box units)")
for rho in (4096,65536,1e70):
    l=rho**-0.5; eps=rho**-0.75; lk=l/np.sqrt(eps); print(f" rho={rho:.3g}: l={l:.3g}, l_k={lk:.3g} = l^(1/4) -> {l**0.25:.3g}; l_k/l={lk/l:.3g}")
print(" physical reading: l_k = l^(1/4) L^(3/4) for probe size L. With l = l_P/3 = 5.4e-36 m:")
for L,name in ((1.0,'1 m'),(1e-18,'1e-18 m (LHC probe)')):
    print(f"  L={name}: l_k = {(5.4e-36)**0.25*L**0.75:.2g} m")
