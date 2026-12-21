"""Frozen support-line maximum under nonaccelerating flat FLRW. Independent checks included."""
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm, beta
from math import exp,sqrt
import hashlib,pathlib
for label,sha in [('mean','8aff444fdb42c0946342aa0011ab287eda097c4c'),('cov','fd8e5697ab61379b07b52efb781ea6713417a4d9')]:
 b=pathlib.Path('desi_'+label+'.txt').read_bytes()
 assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==sha
rows=np.loadtxt('desi_mean.txt',dtype=str,skiprows=1)
z=np.unique(rows[rows[:,2]=='DH_over_rs',0].astype(float))
m=rows[:,1].astype(float);cov=np.loadtxt('desi_cov.txt')
assert cov.shape==(13,13) and np.allclose(cov,cov.T)
L=np.linalg.cholesky(cov)
def unit(z0,label):
 u=(rows[:,0].astype(float)==z0)&(rows[:,2]==label+'_over_rs')
 assert u.sum()==1
 return u.astype(float)
X=np.log1p(z)
M=np.array([unit(t,'DM') for t in z])
Y=np.array([unit(t,'DH')*(1+t) for t in z])
def test(q):
 def dx(x):return x if q==0 else -np.expm1(-q*x)/q
 x=dx(X)
 y=Y*np.exp(q*X)[:,None]
 r=[x[i]*y[i]-M[i] for i in range(6)]
 tags=['O-%.3f'%v for v in z]
 for i in range(6):
  for j in range(i+1,6):
   r.extend([(x[j]-x[i])*y[j]-(M[j]-M[i]),(M[j]-M[i])-(x[j]-x[i])*y[i]])
   tags.extend(['%.3f-%.3f-%s'%(z[i],z[j],s) for s in ['lower','upper']])
 R=np.array(r)
 assert not R[:,0].any() and len(R)==36
 exact=x@M+np.exp(-q*X)@(Y/(1+z[:,None])**2)
 assert np.max(abs(R@exact))<1e-13
 sig=np.sqrt(np.diag(R@cov@R.T))
 H=R/sig[:,None]
 assert np.allclose(np.linalg.norm(H@L,axis=1),1)
 return H,tags
def f(*a):print(*[x if isinstance(x,str) else '%.8g'%x for x in a])
def E(x):return sqrt(.3*(1+x)**3+.7)
alt=np.array([30/E(t) for t in z])@(Y/(1+z[:,None]))+np.array([30*quad(lambda u:1/E(u),0,t)[0] for t in z])@M
H,tags=test(0);D,_=test(.5)
obs=H@m
for name,o in zip(tags,obs):f(name,o)
f('cov offdiag count',np.count_nonzero(np.triu(cov,1)))
f('observed max',max(obs),'local p',norm.sf(max(obs)),'Bonferroni upper',36*norm.sf(max(obs)))
assert obs[2]>2
N=1000000
rng=np.random.default_rng(384811)
draw=[]
for chunk in range(100):
 # include the full covariance, with zero coefficients on DV
 v=rng.standard_normal((10000,13))@L.T
 a=v@H.T
 draw.append(np.column_stack([a.max(1),a[:,:6].max(1),(v@D.T).max(1),(a+H@alt).max(1)]))
sim=np.vstack(draw)
for k,level in enumerate([max(obs),max(obs[:6]),max(D@m)]):
 n=np.count_nonzero(sim[:,k]>=level)
 lo=beta.ppf(.005,n,N-n+1) if n else 0.
 hi=beta.ppf(.995,n+1,N-n) if n<N else 1.
 f(['primary','origins','dust'][k],level,n,n/N,lo,hi)
f('origins exact p',1-np.prod(norm.cdf(max(obs[:6]))*np.ones(6)))
assert np.max(abs((H@cov@H.T)[:6,:6]-np.eye(6)))<1e-12
critical=np.quantile(sim[:,0],.95)
f('critical power',critical,np.mean(sim[:,3]>=critical))
# Separate check by explicit canonical-order indexing, independent scalar variances
v=m[[1,3,5,7,9,12]];w=m[[2,4,6,8,10,11]]
for i in range(6):
 for j in range(i+1,6):
  for k,sign in [(i,1),(j,-1)]:
   a,b=[1,3,5,7,9,12][i],[1,3,5,7,9,12][j]
   c=[2,4,6,8,10,11][k];g=(1+z[k])*(X[j]-X[i])
   var=cov[a,a]+cov[b,b]+g*g*cov[c,c]+2*g*(cov[a,c]-cov[b,c])-2*cov[a,b]
   val=sign*(v[j]-v[i]-w[k]*g)/sqrt(var)
   tag='%.3f-%.3f-%s'%(z[i],z[j],'upper' if k==i else 'lower')
   assert abs(val-obs[tags.index(tag)])<2e-12
f('dust family upper',36*norm.sf(max(D@m)))
