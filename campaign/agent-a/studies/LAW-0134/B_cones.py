import numpy as np
rng=np.random.default_rng(3)
def L_BI(u,b=1.0):
    E,B=u[:3],u[3:]; S=(E@E-B@B)/2; P=E@B
    return b*b*(1-np.sqrt(1-2*S/b**2-P*P/b**4))
def L_EH(u,k=0.05):
    E,B=u[:3],u[3:]; S=(E@E-B@B)/2; P=E@B
    return S+k*(4*S*S+7*P*P)
def hess(L,u,h=1e-4):
    n=len(u);H=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            e_i=np.eye(n)[i]*h; e_j=np.eye(n)[j]*h
            H[i,j]=(L(u+e_i+e_j)-L(u+e_i-e_j)-L(u-e_i+e_j)+L(u-e_i-e_j))/(4*h*h)
    return H
def cross(k): return np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
def speeds(L,u,k):
    H=hess(L,u); A=H[:3,:3]; LEB=H[:3,3:]; LBE=H[3:,:3]; LBB=H[3:,3:]; K=cross(k)
    Bm=-K@LBE+LEB@K; C=-K@LBB@K
    # companion form for (w^2 A + w Bm + C)x=0
    Ai=np.linalg.inv(A)
    M=np.block([[np.zeros((3,3)),np.eye(3)],[-Ai@C,-Ai@Bm]])
    w=np.linalg.eigvals(M); w=np.sort(np.real(w[np.abs(w)>1e-6]))
    return w[w>0]
def ok(u):
    E,B=u[:3],u[3:]; S=(E@E-B@B)/2; P=E@B; return 1-2*S-P*P>0.2
for name,L in (("Born-Infeld",L_BI),("Euler-Heisenberg-like",L_EH)):
    worst=0;maxv=0
    for _ in range(200):
        u=rng.normal(size=6)*0.4
        if not ok(u): continue
        k=rng.normal(size=3); k/=np.linalg.norm(k)
        v=speeds(L,u,k)
        if len(v)==2: worst=max(worst,abs(v[0]-v[1])); maxv=max(maxv,v.max())
    print(f"{name}: max polarization speed split {worst:.2e}, max speed {maxv:.4f}")
