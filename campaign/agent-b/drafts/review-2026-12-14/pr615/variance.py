# Independent check of LAW-0288 identity sum p z = 1, Var_p z = t a = 3(1-1/R)
import numpy as np
rng=np.random.default_rng(615); worst=0
for trial in range(2000):
    N=rng.integers(1,6); t=rng.uniform(.05,12)
    u=rng.normal(size=N); u*=rng.uniform(.05,.95)/np.linalg.norm(u)   # A=|u|^2<1
    Om2=rng.uniform(.5,20,size=N); a=np.sum(u**2/Om2)
    if t*a>=3: continue
    M=np.eye(N+1); M[0,1:]=-u; M[1:,0]=-u
    V=np.diag(np.r_[t,Om2]); Vh=np.diag(1/np.sqrt(np.diag(V)))
    B=t*Vh@M@Vh; z,W=np.linalg.eigh(B); p=W[0]**2
    # z_r = t/omega_r^2 where omega^2 solve V x = w^2 M x
    w2=np.sort(np.real(np.linalg.eigvals(np.linalg.solve(M,V))))
    zr=np.sort(t/w2); 
    R=1/(1-t*a/3)
    mean=p@z; var=p@(z-mean)**2
    worst=max(worst,abs(mean-1),abs(var-3*(1-1/R)),np.max(abs(np.sort(z)-zr)))
print("trials ok, worst deviation", worst)
# A's competing model numbers
u2,Om2,b,t=1/4,4,1/12,12
F=Om2-u2*t*(1/3+2*b*t/3-b**2*t**2); Rb=1+u2*t*(1+b*t)**2/(3*F)
print("rival F_b",F,"R_b",Rb,"minimal R",1/(1-t*u2/Om2/3),"variance",t*u2/Om2)
