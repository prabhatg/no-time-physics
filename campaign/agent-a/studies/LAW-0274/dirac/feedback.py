import numpy as np
from scipy.optimize import least_squares
Z=91.19
M=2.435e18
x0=np.array([59.,29.57,8.47])
p=2*np.pi
# MSSM matter in order Q,U,D,L,E.
C=np.array([[1/60,.75,4/3],[4/15,0,4/3],[1/15,0,4/3],[.15,.75,0],[.6,0,0]])
sfr=np.array([[.1,1.5,1],[.8,0,.5],[.2,0,.5],[.3,.5,0],[.6,0,0]])
sm=np.array([4.1,-19/6,-7])
# double for Q,U counts, two chiral fields per Dirac pair
vf=np.array([30000,100000,100000,1100])
v=sfr[:4]*np.array([4,4,2,2])[:,None]
adj=np.array([[0,8/3,0],[0,0,4],[0,1/3,0],[0,0,.5],[0,1/3,0],[0,0,.5]])
H=np.array([.5,5/6,0])
I=np.vstack([v*2/3,adj,H,v/3,sfr])
assert np.allclose(sm+I.sum(axis=0),[11.2,10,7])
def masses(g,Hm,x):
    soft=np.sqrt(C@(g**2*np.log(4)/np.pi/x))
    return np.r_[vf,g[1:],2*g[1:],g[1:],Hm,np.hypot(vf,soft[:4]),soft]
def run(mu,m):
    return x0-(np.log(np.asarray(mu)[...,None]/Z)*sm+np.maximum(0,np.log(np.asarray(mu)[...,None]/np.maximum(Z,m)))@I)/p
def residual(u,M1,Hm,details=False):
    g=np.r_[M1,np.exp(u[:2])]
    mu=np.exp(u[2])
    x=u[3:]
    m=masses(g,Hm,x)
    r=np.diag(run(g,m))
    y=run(mu,m)
    if details:return mu,g,x,m,y
    return np.r_[y[:2]-y[2],r-x]
def solve(bino,hm):
    seed=np.r_[np.log([1e14,1e14,1e17]),[28,18,12]]
    r=least_squares(residual,seed,args=(bino,hm),bounds=(np.r_[np.log([1e5]*2+[10**15.5]),[5]*3],np.r_[np.log([M]*3),[65]*3]))
    assert r.success and r.cost<1e-7
    t=least_squares(lambda u:np.r_[residual(u,bino,hm),u[0]-r.x[0]],r.x,gtol=1e-13,xtol=1e-13,ftol=1e-13)
    assert t.success and max(abs(t.fun))<1e-9
    mu,g,x,m,y=residual(t.x,bino,hm,True)
    v=run(m[m<mu],m)
    fail=[]
    if min(v[:,0]-v[:,1])<=0:fail.append('earlier')
    if min(m)<Z or max(m)>mu:fail.append('outside')
    if min(y)<=5 or max(abs(y-y[0]))>1e-8 or not (10**15.5<=mu<=M):fail.append('gauge')
    # Recompute the feedback iteratively at the new masses, starting from fixed x.
    itr=np.array([50.,30.,20.])
    for _ in range(40):
        itr=np.diag(run(g,masses(g,hm,itr)))
    assert max(abs(x-itr))<1e-7
    print(' '.join(f'{j:.8g}' for j in (bino,hm,*g[1:],mu,y[0],min(v[:,0]-v[:,1]))),'+'.join(fail) or 'ok')
    return mu,g,x,m,y,fail
print('M1 H M2 M3 crossing x first_margin status')
for m1 in [1e4,1e10,1e13,1e15,1e16]:
    for higgs in [1e3,1e8,1e12,1e15,1e16]:
        out=solve(m1,higgs)
        if (m1,higgs)==(1e15,1e15):primary=out
mu,g,x,m,y,fail=primary
assert not fail and max(m[-9:])<min(g)
for name,v in [('couplings_x',x),('gauginos',g),('exotic_S_masses',m[-9:-5]),('sfermions',m[-5:])]:
    print(name,*[f'{t:.13g}' for t in v])
# Recreate massless-threshold competitor by swapping R,I and introducing
# local quartics. All gauge steps fixed at the original crossing.
ms=m.copy()
ms[6:10]=m[[8,9,6,7]]
assert max(abs(run(mu,m)-run(mu,ms)))<1e-12
# Without independent scalar compensation the swap changes sfermion thresholds.
ms[-9:-5]=vf
ms[-5:]=Z
print('swap_reset_to_light x_at_same_mu',*[f'{a:.9g}' for a in run(mu,ms)])
# Sensitivity to a factor-two change in the wino only.
for factor in [.5,2]:
    gg=g*np.array([1,factor,1]);it=x.copy()
    for _ in range(40):it=np.diag(run(gg,masses(gg,1e15,it)))
    print('wino',factor,'x_at_same_mu',*[f'{a:.9g}' for a in run(mu,masses(gg,1e15,it))])
