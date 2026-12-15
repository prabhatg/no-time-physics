"""Agent B, LAW-0199 review. Independent numpy check of the soft light speed
c^2 = 5<d_x^2 v_y^2/x^5>/<d_x^2/x^5> for separable K=1+sum f(p_i), and two questions:
(1) does the eta=0 defect close logarithmically under refinement (continuum log)?
(2) over the whole separable class, how fast must charged modes move for c=1?"""
import numpy as np, sys
from scipy.optimize import minimize
def rounded(W,L,eta):
    a=2*np.pi/W; t=2*np.pi*np.arange(L)/L
    z=3*(2+np.cosh(a))/(2+np.cos(t)); h=np.arccosh(z-2)
    dz=3*(2+np.cosh(a))*np.sin(t)/(2+np.cos(t))**2       # dz/dt
    hp=dz/np.sqrt((z-2)**2-1+1e-300)                       # dh/dt
    hp[0]=0.0
    s=np.sin(t/2); c=np.cos(t/2)
    f=(h*h+eta*s**8)/a**2-1
    d=(2*h*hp+eta*4*c*s**7)/a                               # df/dp = (1/a^2)(dF/dt)*a
    return f,d
def speeds(f,d):
    X=1+f[:,None,None]+f[None,:,None]+f[None,None,:]
    dx2=(d**2)[:,None,None]; dy2=(d**2)[None,:,None]; dz2=(d**2)[None,None,:]
    x5=X**2.5
    num=(dx2*dy2/(4*X)/x5).mean(); den=(dx2/x5).mean()
    c=np.sqrt(5*num/den)
    v=np.sqrt((dx2+dy2+dz2)/(4*X))          # full 3D group speed
    vax=np.sqrt(d**2/(4*(1+f)))             # single-axis group speed
    return c,v.max(),vax.max()
print("# check against A at W=16,L=64 (A: eta root in [3.0185,3.0195], c<.99 for eta in [0,1])")
for eta in [0,0.5,1,3.0185,3.019,3.0195]:
    c,v,va=speeds(*rounded(16,64,eta)); print(f"eta={eta:<7} c_IR={c:.7f} max3D_v={v:.4f} max_axial_v={va:.4f}")
print("# (1) eta=0 under refinement at fixed side 8pi, L=4W")
for W in [8,12,16,24,32,48,64,96,128]:
    c,v,va=speeds(*rounded(W,4*W,0)); print(f"W={W:<4} c_IR={c:.5f} 1/(1-c^2)={1/(1-c*c):8.3f}  axial_vmax={va:.4f}")
sys.stdout.flush()
print("# (2) separable local class f=(1/a^2) sum_k c_k(1-cos k t), sum c_k k^2 = 2 (unit matter speed)")
W,L=16,64; a=2*np.pi/W; t=2*np.pi*np.arange(L)/L; K=6
def fam(q):
    ck=np.concatenate([[ (2-np.dot(q,np.arange(2,K+1)**2)) ],q])
    k=np.arange(1,K+1)
    f=(ck[:,None]*(1-np.cos(np.outer(k,t)))).sum(0)/a**2
    d=(ck[:,None]*k[:,None]*np.sin(np.outer(k,t))).sum(0)/a
    return f,d
def front(V):
    best=None
    rng=np.random.default_rng(1)
    for trial in range(12):
        q0=rng.normal(0,0.05,K-1)
        def obj(q):
            f,d=fam(q)
            if (1+f).min()<0.5: return 10.0
            c,v,va=speeds(f,d)
            return -c+50*max(0,v-V*c)**2+50*max(0,-(1+3*f).min()+1)**2
        r=minimize(obj,q0,method='Nelder-Mead',options=dict(maxiter=3000,xatol=1e-7,fatol=1e-10))
        f,d=fam(r.x); c,v,va=speeds(f,d)
        if v<=V*c*1.0005 and (best is None or c>best[0]): best=(c,v,va,r.x)
    return best
for V in [1.00,1.01,1.05,1.10,1.20,1.30]:
    b=front(V)
    if b: print(f"bound |v|<={V:.2f}c: best c_IR={b[0]:.5f} (3D vmax {b[1]:.4f}, axial {b[2]:.4f}) coeffs={np.round(b[3],4)}")
    else: print(f"bound |v|<={V:.2f}c: no feasible point found")
    sys.stdout.flush()
