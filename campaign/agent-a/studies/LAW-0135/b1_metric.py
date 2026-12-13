# Agent B check of LAW-0134 metric.md: open metric, principal symbols, spinor cone
import numpy as np
rng=np.random.default_rng(7)
eta=np.diag([-1.,1,1,1])
worst=dict(G=0,S=0,sym=0,dirac=0,dirac_g=0)
for trial in range(400):
    rank=trial%5
    dphi=rng.normal(size=(rank,4))*0.4           # scalar gradients (static gauge)
    g=eta+dphi.T@dphi
    if np.linalg.det(g)>=0: continue
    A=rng.normal(size=(4,4))*0.35; f=A-A.T
    M=g+f
    if -np.linalg.det(M)<=0: continue
    Q=np.linalg.inv(M); S=(Q+Q.T)/2; gi=np.linalg.inv(g)
    G=g-f@gi@f
    worst['G']=max(worst['G'],np.abs(M.T@gi@M-G).max(),np.abs(M@gi@M.T-G).max())
    worst['S']=max(worst['S'],np.abs(S@G-np.eye(4)).max())
    # principal symbol: second t-derivative of sqrt(-det M(t)) / sqrt(-det M)
    k=rng.normal(size=4); a=rng.normal(size=4); u2=abs(rng.normal())
    def F(t):
        Mt=M+t*(np.outer(k,a)-np.outer(a,k))+t*t*u2*np.outer(k,k)
        return np.linalg.det(Mt)/np.linalg.det(M)
    ts=np.linspace(-.1,.1,9); co=np.polyfit(ts,[F(t) for t in ts],4)[::-1]
    al=k@Q@k; be=k@Q@a; ga=a@Q@k; de=a@Q@a
    c1=ga-be; c2=al*(de+u2)-be*ga
    worst['sym']=max(worst['sym'],abs(co[1]-c1)/(1+abs(c1)),abs(co[2]-c2)/(1+abs(c2)))
    # and the paper's symmetric form: 1/2{alpha(|u|^2+a S a) - (k S a)^2} equals c2/2 - c1^2/8 ?
    form=0.5*(al*(u2+a@S@a)-(k@S@a)**2)
    worst['sym']=max(worst['sym'],abs(form-(c2/2-c1**2/8)))
    # kappa-symmetric D-brane fermion: operator (M^-1)^{ab} Gamma_b k_a, Gamma wrt induced g
    v=Q.T@k   # v^b = (M^-1)^{ab} k_a
    worst['dirac']=max(worst['dirac'],abs(v@g@v - k@S@k), abs((Q@k)@g@(Q@k)-k@S@k))
print({k:f"{v:.2e}" for k,v in worst.items()})
# g-spinor vs G cone: transverse magnetic, B/sqrt(T)=3/4, wave along x
B=0.75; g=eta; f=np.zeros((4,4)); f[1,2]=B; f[2,1]=-B
G=g-f@np.linalg.inv(g)@f; print("G diag",np.diag(G),"open-cone speed^2 along x",(-G[0,0])/G[1,1], "g-cone 1")
