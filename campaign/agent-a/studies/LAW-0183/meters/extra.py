from measure import GAM, K, np, absorb, flight, line, pi, roots_legendre
from scipy.linalg import solve_continuous_lyapunov

def race(g,w,ratio=1):
    X=np.array([[0,1.],[1.,0]])
    D=np.diag([0.,1.]);I=np.eye(2)
    A,B=np.kron(D,I),np.kron(I,D)
    H=(g*np.kron(X,I)+w*np.kron(I,X))/2
    effects=np.array([.4*A,.4*ratio*B,.08*np.eye(4)])
    L=-1j*H-effects.sum(axis=0)/2
    R=solve_continuous_lyapunov(L,-np.diag([1.,0.,0.,0.]))
    p=np.array([np.trace(E@R).real for E in effects])
    assert min(p)>0 and abs(sum(p)-1)<1e-10
    return [*p,p[1]-p[0]]
print("carrier photon loss asymmetry")
for i,(a,b) in enumerate([(.774426944539,.960289411229),(1.05280984302,1.30548420535)]):
    for w in [a,b,2*np.arcsinh(.5*np.sqrt(i+1))]:
        for f in [1,1.1]:
            print("old",line(a,w,f,*race(a,w,f)))
for m in [.1,0.]:
    for v in [.8,1.]:
        g=np.hypot(m,1.2*v)-np.hypot(m,.6*v)
        print("new",line(m,v,g,*race(g,.6)))
def compact(L,H,dt):
    x,y,z=np.indices((L,L,H))
    d=4*(np.sin(pi*x/L)**2+np.sin(pi*y/L)**2+np.sin(pi*z/H)**2)
    inv=1/np.where(d>0,d,np.inf)
    G,J=[np.fft.ifftn(t).real for t in [inv,inv**2]]
    r=(4,4,2);other=(4,-4,2);ax=(6,0,0);zero=(0,0,0);ref=(12,0,0)
    stat=12/(1+(G[r]-G[ref])/(G[ax]-G[ref]))
    mech=6*(J[zero]-J[r])/(J[zero]-J[ax])
    levels,ix=np.unique(d.round(12).ravel(),return_inverse=True)
    t=np.arange(round(640/dt)+1)*dt
    modes=np.exp(-1j*np.sqrt(levels)[:,None]*t)
    curves=[]
    for a,b,c in [zero,ax,r,other]:
        weights=d*np.cos(2*pi*((a*x+b*y)/L+c*z/H))/d.sum()
        curves.append(np.bincount(ix.ravel(),weights=weights.ravel())@modes)
    f=flight(np.array(curves),t)
    assert abs(G[r]-G[other])+abs(J[r]-J[other])+abs(f[3,2]-f[3,3])<1e-9
    print("H L dt static mech photon P.05 P.10",H,L,line(dt,stat,mech,f[3,2],*f[:2,2]))
for H in [8,32]:
    for L in [32,64]:
        for h in [.125,.0625]:compact(L,H,h)
