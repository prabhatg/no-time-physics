import sys,os
sys.path.insert(0,'/home/claude/scratch/w680/campaign/agent-a/studies/LAW-0320')
os.chdir('/home/claude/scratch/w680/campaign/agent-a/studies/LAW-0320')
import numpy as np, io, contextlib
from itertools import product
from scipy.special import softmax
from scipy.optimize import brentq
src=open('feedback.py').read().split('rows=[]')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
print("1. Contact-term scan of the central count response (feedback.py baseline and variants)")
for m,alpha in [(1,.5),(.02,.5),(1,0),(1,1)]:
    z={q:np.array([patch(w,alpha,m,q) for w in W]) for q in (0,1,-1)}
    def resp(c,fixed=False):
        lp=logprior.copy()
        if fixed: lp=np.where(N.sum(1)==15,lp,-np.inf)
        s=lambda q,cc: softmax(lp+z[q]-2*cc*q*q*W[:,1])@N[:,1]
        return .5*(s(1,c)+s(-1,c))-s(0,0)
    cs=[-1,-.75,-.5,-.25,0,1]
    cstar=brentq(resp,-1,0)
    cstarF=brentq(lambda c:resp(c,True),-1,0)
    print(f" m={m} alpha={alpha}: "+" ".join(f"c={c:+.2f}:{resp(c):+.5f}" for c in cs)+f"  zero at c*={cstar:.5f}; fixed total c*={cstarF:.5f}")
# local energy of the source at the middle link: <dH> = W*(q^2/2 + c q^2) + W q <X>; check <X>=0 by charge conjugation average
print(" Net source energy coefficient per unit W is (1/2+c)q^2; it is negative for c<-1/2.")
print()
print("2. Moment inequality m_-1 * m_1 >= m_0^2 (Pitaevskii-Stringari form) on random positive spectra")
rng=np.random.default_rng(0);worst=1e9
for t in range(20000):
    k=rng.integers(1,8);z_=rng.exponential(1,k)+1e-3;w_=rng.exponential(1,k)
    r=(w_/z_).sum()*(w_*z_).sum()/(w_.sum())**2;worst=min(worst,r)
print(f" min ratio over 20000 spectra = {worst:.6f} (>=1, equality only for a single level)")
print(" chi=2 m_-1, W'=2 m_1, P'=2 m_0 gives chi W' >= P'^2; saturation fraction = m_0^2/(m_-1 m_1).")
print()
print("3. Dark-to-baryon ratio from Planck 2018 (TT,TE,EE+lowE+lensing): 0.1200/0.02237 =",round(0.1200/0.02237,4))
print()
print("4. Dressed source free energy per unit middle weight vs the zero of the response")
for m,alpha in [(1,.5),(.02,.5),(1,0),(1,1)]:
    z={q:np.array([patch(w,alpha,m,q) for w in W]) for q in (0,1,-1)}
    dF=-(0.5*(z[1]+z[-1])-z[0])/2.0   # beta=2
    A=np.c_[W[:,1],np.ones(len(W)),W[:,0]+W[:,2]]
    coef,*_=np.linalg.lstsq(A,dF,rcond=None)
    # average slope dF/dW_middle across the grid
    print(f" m={m} alpha={alpha}: dressed tension (slope of dF in W_mid) = {coef[0]:.5f}; -c* would be the tension if the response tracks it")
