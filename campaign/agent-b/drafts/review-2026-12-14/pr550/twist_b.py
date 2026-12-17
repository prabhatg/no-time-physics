# Agent B independent check of the LAW-0256 matched pair y_j = a cos(x + sin(j v)/j), j=1,2.
# Own pseudo-spectral RK4 solver (not A's plane.py). Same units: p' = Lap y + y^3(1-y^4)/4,
# K=16<p^2>, U=<(1-y^4)^2>, D=16<|grad y|^2>, w=(K-U-D/3)/E, N=<y^8>. Box side 2pi/k, k=.1.
import numpy as np, sys
a=.85; k=.1
def run(n,j,T=20.0,dt=0.005):
    L=2*np.pi/k; s=np.arange(n)*2*np.pi/n
    X,V=np.meshgrid(s,s,indexing='ij')
    y=a*np.cos(X+np.sin(j*V)/j); p=np.zeros_like(y)
    kk=np.fft.fftfreq(n,d=L/n)*2*np.pi; KX,KV=np.meshgrid(kk,kk,indexing='ij'); K2=KX**2+KV**2
    lap=lambda f: np.real(np.fft.ifft2(-K2*np.fft.fft2(f)))
    def grad2(f):
        F=np.fft.fft2(f); return np.real(np.fft.ifft2(1j*KX*F))**2+np.real(np.fft.ifft2(1j*KV*F))**2
    rhs=lambda y,p:(p, lap(y)+y**3*(1-y**4)/4)
    out=[]; steps=int(round(T/dt)); every=int(round(0.5/dt))
    for i in range(steps+1):
        if i%every==0:
            Kk=16*np.mean(p**2); U=np.mean((1-y**4)**2); D=16*np.mean(grad2(y)); E=Kk+U+D
            out.append((i*dt,E,np.mean(y**8),(Kk-U-D/3)/E))
        if i==steps: break
        k1=rhs(y,p); k2=rhs(y+dt/2*k1[0],p+dt/2*k1[1]); k3=rhs(y+dt/2*k2[0],p+dt/2*k2[1]); k4=rhs(y+dt*k3[0],p+dt*k3[1])
        y=y+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); p=p+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    return np.array(out)
# analytic one-point statistics at t=0: Laplacian = -a cos(phi)(1+cos^2(jv)) + a j sin(phi) sin(jv)
for j in (1,2):
    print("j=%d: E[Lap|y] = -1.5 y ; Var(Lap) - Var(E[Lap|y]) = a^2 (j^2/4 + ...)" % j)
rng=np.random.default_rng(1); ph=rng.uniform(0,2*np.pi,2_000_000); v=rng.uniform(0,2*np.pi,2_000_000)
for j in (1,2):
    lapv=-a*np.cos(ph)*(1+np.cos(j*v)**2)+a*j*np.sin(ph)*np.sin(j*v)
    yv=a*np.cos(ph); gx=-a*np.sin(ph); gv=-a*np.sin(ph)*np.cos(j*v)
    print("j=%d  <y^8>=%.5f <gx^2>=%.5f <gv^2>=%.5f  slope <Lap y>/<y^2>=%.4f  Var(Lap)=%.4f"%(j,np.mean(yv**8),np.mean(gx**2),np.mean(gv**2),np.mean(lapv*yv)/np.mean(yv**2),np.var(lapv)))
res={}
for j in (1,2):
    res[j]=run(int(sys.argv[1]) if len(sys.argv)>1 else 96,j)
print(" t     w(j=1)    w(j=2)   N1      N2")
for r1,r2 in zip(res[1],res[2]):
    print("%5.1f %9.5f %9.5f %7.4f %7.4f"%(r1[0],r1[3],r2[3],r1[2],r2[2]))
for j in (1,2):
    r=res[j]; m=r[:,0]>=10; print("j=%d mean w over t in [10,20]: %.4f ; energy drift %.1e"%(j,r[m,3].mean(),abs(r[-1,1]/r[0,1]-1)))
