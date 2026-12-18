# B checks for LAW-0289 (#617)
import numpy as np
rng=np.random.default_rng(617)
# 1. A's fastest characteristic: v^2 = 1+|gamma| sqrt(sum n^4), axial, gamma=1/2
print("1. axial fastest speed sqrt(1.5) =",np.sqrt(1.5))
# 2. A's gradient-pencil bound C <= v^2(1-v^2)/Delta_min for 0<=K<=I
worst=-1
for _ in range(20000):
    n=rng.integers(2,7); X=rng.normal(size=(n,n)); S=X@X.T
    w,U=np.linalg.eigh(S); w=w/w.max()*rng.uniform(.2,1); K=U@np.diag(w)@U.T   # 0<=K<=I
    D=rng.uniform(.5,10,size=n-1); v2=K[0,0]; C=np.sum(K[1:,0]**2/D)
    worst=max(worst,C-v2*(1-v2)/D.min())
print("2. max of C - v^2(1-v^2)/Delta_min over 20000 random cases:",worst,"(<=0 means bound holds)")
# 3. B: Herglotz extension. Any positive spectral self-energy Pi(z)=-int rho(s)/(s-z) ds, rho>=0,
#    with principal symbol k^2 (front speed 1): omega^2 = k^2 + m^2 + Pi(omega^2).
#    Below threshold dPi/dz = -int rho/(s-z)^2 < 0, so d omega^2/d k^2 = 1/(1-Pi') < 1.
#    Applies to mass mixing (rho const), time-derivative mixing (rho ~ s), and continua.
worst=0
for _ in range(20000):
    J=rng.integers(1,6); s=rng.uniform(1,30,size=J); r=rng.exponential(1,size=J)*rng.uniform(0,1)
    m2=rng.uniform(0,.5); k2=rng.uniform(0,.3)
    Pi=lambda z: -np.sum(r/(s-z)); dPi=lambda z: -np.sum(r/(s-z)**2)
    # solve lowest branch by bisection below min(s)
    lo,hi=-50,s.min()-1e-9
    f=lambda z: z-k2-m2-Pi(z)
    if f(lo)>0: continue
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>0: hi=mid
        else: lo=mid
    z=(lo+hi)/2; slope=1/(1-dPi(z))
    worst=max(worst,slope)
print("3. max low-branch slope d omega^2/dk^2 with positive spectral weight:",worst,"(<1: strictly subluminal)")
# continuum example: rho(s)=g on [s0,inf) with cutoff
g,s0,L=0.3,4.0,400.0
ss=np.linspace(s0,L,200001); 
def Pi_c(z): return -np.trapezoid(g/(ss-z),ss)
def dPi_c(z): return -np.trapezoid(g/(ss-z)**2,ss)
print("   continuum rho=0.3 on [4,400]: slope at omega^2=0:",1/(1-dPi_c(0.0)))
# 4. lattice nearest-neighbour band: group speed <= 1 everywhere (front set at k=0)
k=rng.uniform(-np.pi,np.pi,size=(400000,3)); m=0.0
E=np.sqrt(m**2+np.sum(2-2*np.cos(k),axis=1))+1e-300
vg=np.linalg.norm(np.sin(k),axis=1)/E
print("4. max group speed of 3D nearest-neighbour band (m=0):",vg.max(),"; m=1:",
      (np.linalg.norm(np.sin(k),axis=1)/np.sqrt(1+np.sum(2-2*np.cos(k),axis=1))).max())
# 5. Coleman-Glashow style: species-dependent maximal speed in the rod completion
for m_ in (1.0,2.0):
    gam,Dl=0.5,3.0
    for kk in (2.0,20.0):
        kv=np.array([kk,0,0]); D=np.sqrt(Dl**2+4*gam**2*np.sum(kv**4))
        Em=np.sqrt(kk**2+m_**2+(Dl-D)/2); J=kv[0]-2*gam**2*kv[0]**3/D
        print("5. m=%.0f k=%5.1f axial group speed %.6f"%(m_,kk,J/Em))
