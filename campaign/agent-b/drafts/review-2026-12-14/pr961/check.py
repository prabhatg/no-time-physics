import numpy as np, scipy.linalg as sl, scipy.optimize as so
rng=np.random.default_rng(7)
print("1. allocation: min tr(X P^-1), trP=1 -> P=sqrtX/tr sqrtX, value (tr sqrtX)^2")
worst=0
for k in range(200):
    A=rng.normal(size=(3,3)); X=A@A.T+0.1*np.eye(3)
    R=sl.sqrtm(X).real; s=np.trace(R); P=R/s
    val=np.trace(X@np.linalg.inv(P))
    # random perturbation check: any other P gives larger
    for j in range(20):
        B=rng.normal(size=(3,3)); B=(B+B.T)/2; B-=np.trace(B)/3*np.eye(3)
        Q=P+0.01*B
        if np.all(np.linalg.eigvalsh(Q)>0): worst=min(worst,np.trace(X@np.linalg.inv(Q))-val)
    # equal areas: P^-1 X P^-1 = s^2 I
    assert np.allclose(np.linalg.inv(P)@X@np.linalg.inv(P),s**2*np.eye(3),atol=1e-8)
    assert abs(val-s**2)<1e-8*s**2
print("  200 random X: value=s^2, P^-1XP^-1=s^2 I; min perturbation gain",worst)
X=np.diag([4,1,1.]); P=sl.sqrtm(X).real; P/=np.trace(P); print("  diag(4,1,1) first share",P[0,0],"cost",np.trace(X@np.linalg.inv(P)))
# quartic rival: cost 4/u+4/(1-u)+13.5 lam (u-1/3)^4 ; check reduction
lam=64
def E(u):
    p=np.array([u,(1-u)/2,(1-u)/2]); Pm=np.diag(p)
    d=Pm-np.eye(3)/3
    return np.trace(X@np.linalg.inv(Pm))+lam*np.trace(X)*np.trace(d@d)**2
r=so.minimize_scalar(E,bounds=(0.34,0.7),method='bounded',options={'xatol':1e-12})
print("  quartic lam=64: u=%.6f cost=%.5f"%(r.x,r.fun), " check reduced form", 4/r.x+4/(1-r.x)+13.5*lam*(r.x-1/3)**4)
print("2. optical commutator: W=1-2 sin^4(th/2) sin^2 g")
def U(th,n): n=np.array(n)/np.linalg.norm(n); s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); return sl.expm(-1j*th/2*np.einsum('i,ijk->jk',n,s))
for g in [np.pi/2,np.pi/4,0]:
    u=U(np.pi/2,[1,0,0]); v=U(np.pi/2,[np.cos(g),np.sin(g),0]); C=u@v@np.linalg.inv(u)@np.linalg.inv(v)
    print("  gamma=%.3f  Re tr/2=%.6f  formula=%.6f"%(g,np.trace(C).real/2,1-2*np.sin(np.pi/4)**4*np.sin(g)**2))
print("3. constants")
G=6.67430e-11; hbar=1.054571817e-34; c=299792458.; Lam=1.1e-52; eV=1.602176634e-19
x=G*Lam*hbar/c**3; print("  G Lam hbar/c^3=%.4e; 1/(16pi)=%.7f; ratio needed %.4e"%(x,1/(16*np.pi),1/(16*np.pi)/x))
GM=3.986004418e14; R=6.371e6; H=Lam/3
w=GM/(c**2*R**3); E0=hbar*c*(H**2+2*w**2)**0.25/eV
print("  Earth-surface gap %.4e eV (A 9.7181e-19)"%E0)
q=-3*w**2/(H**2+2*w**2); print("  q=%.6f  dlnOmega/dr=%.4e per m (A -2.3544e-7)"%(q,q/R))
mu=GM/c**2; y=(mu/R)/(1-2*mu/R)  # y=rf'/(2f) with H~0
print("  circular beta^2=(q+y)/(1+q)=%.5f"%((q+y)/(1+q)))
print("  crossing w=H at r=%.3e m (A 4.95e16)"%((3*GM/(c**2*Lam))**(1/3)))
r=R+642e3; print("  alpha bound at GP-B: (mu/r)/1.5=%.4e (A 4.22e-10)"%((mu/r)/(1-2*mu/r)/1.5))
# GP-B geodetic check from K: dchi=2pi(1-sqrt(1-3mu/r)) per orbit, orbits per year
T=2*np.pi*np.sqrt(r**3/GM); n=3.15576e7/T
geo=2*np.pi*(1-np.sqrt(1-3*mu/r))*n*180/np.pi*3600e3
print("  GP-B geodetic (q=0, circular, r=R+642km): %.1f mas/yr (measured 6601.8+-18.3)"%geo)
# exterior shares: M=diag(H+2w,H-w,H-w)/Lambda
print("  shares M/Lambda at Earth: first %.3e, others %.3e (two negative)"%((H+2*w)/Lam,(H-w)/Lam))
# Schwarzschild exterior Weyl type D eigenvalues -2,1,1 (Psi2): trace-free part
print("  trace-free part of M at Earth ~ w*diag(2,-1,-1): type D Weyl")
