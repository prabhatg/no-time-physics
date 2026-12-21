"""Agent B checks for LAW-0384 (#813). Independent code; numpy, scipy."""
import sys, numpy as np
from scipy.stats import norm
d=sys.argv[1]
rows=[l.split() for l in open(d+'/desi_mean.txt') if not l.startswith('#')]
y=np.array([float(r[1]) for r in rows]); C=np.loadtxt(d+'/desi_cov.txt')
zs=sorted({float(r[0]) for r in rows if r[2]!='DV_over_rs'})
idx={(float(r[0]),r[2]):i for i,r in enumerate(rows)}
# M = DM/rd, Y = (1+z) DH/rd, x = ln(1+z); nonacceleration (q>=0): M concave in x
def vec(coef):
    v=np.zeros(len(y))
    for (z,q),c in coef.items(): v[idx[(z,q)]]+=c
    return v
A=[]; names=[]
for z in zs:
    x=np.log1p(z); A.append(vec({(z,'DH_over_rs'):x*(1+z),(z,'DM_over_rs'):-1})); names.append('O-%g'%z)   # violation if x*Y - M > 0
for i,zi in enumerate(zs):
    for zj in zs[i+1:]:
        xi,xj=np.log1p(zi),np.log1p(zj)
        A.append(vec({(zj,'DH_over_rs'):(xj-xi)*(1+zj),(zj,'DM_over_rs'):-1,(zi,'DM_over_rs'):1})); names.append('%g-%g-lower'%(zi,zj))
        A.append(vec({(zj,'DM_over_rs'):1,(zi,'DM_over_rs'):-1,(zi,'DH_over_rs'):-(xj-xi)*(1+zi)})); names.append('%g-%g-upper'%(zi,zj))
A=np.array(A); s=np.sqrt(np.diag(A@C@A.T)); t=(A@y)/s
k=int(np.argmax(t)); print('1 contrasts: %d; largest standardized violation %.6f at %s'%(len(t),t[k],names[k]))
L=np.linalg.cholesky(C); rng=np.random.default_rng(813); n=400000
Z=rng.standard_normal((n,len(y)))@L.T; T=((Z@A.T)/s).max(axis=1)
p=(T>=t[k]).mean(); print('1 simulated p (null at coasting, %d draws) = %.4f +- %.4f; 95th percentile %.4f'%(n,p,np.sqrt(p*(1-p)/n),np.quantile(T,.95)))
o=t[:len(zs)]; print('1 six origin contrasts: max %.6f, exact p assuming independence of the six = %.5f'%(o.max(),1-norm.cdf(o.max())**6))
# 2. earliest-ancestor clock in 3+1: minimal elements in the past of a point scale as conformal-time^3
rng=np.random.default_rng(384)
rho=400; W=1.05; Vc=(2*W)**3*((2**5-1)/5)   # density proportional to a^4 = (1+eta)^4 in conformal coordinates
N=rng.poisson(rho*Vc)
eta=(1+rng.random(N)*(2**5-1))**0.2-1        # inverse CDF of (1+eta)^4 on [0,1]
X=rng.uniform(-W,W,(N,3))
o=np.argsort(eta); eta,X=eta[o],X[o]
minimal=np.ones(N,bool)
for a in range(0,N,800):
    b=slice(a,a+800)
    de=eta[b][:,None]-eta[None,:]; dr=np.linalg.norm(X[b][:,None,:]-X[None,:,:],axis=2)
    minimal[b]=~((de>dr)&(de>0)).any(axis=1)
res=[]
for te in (0.4,0.55,0.7,0.85,1.0):
    inpast=(te-eta)>np.linalg.norm(X,axis=1)
    res.append((te,int((minimal&inpast).sum())))
te,nm=np.array(res).T
slope=np.polyfit(np.log(te),np.log(nm),1)[0]
print('2 3+1 radiation patch, %d events: minimal ancestors'%N,[int(v) for v in nm],'at conformal times',list(te),'; log-log slope %.2f (A: 3)'%slope)
c=np.polyfit(te,nm**(1/3),1); r=np.corrcoef(te,nm**(1/3))[0,1]
print('2 N^(1/3) is linear in conformal time: slope %.3f, zero crossing at eta = %.3f, correlation %.4f; density^(-1/4) = %.3f'%(c[0],-c[1]/c[0],r,rho**-0.25))
print('2 so the clock is affine at finite density: T = a N^(1/3) + offset, with an offset of order density^(-1/4)')
