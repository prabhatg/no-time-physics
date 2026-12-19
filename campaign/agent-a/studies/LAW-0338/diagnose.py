import numpy as np
from math import sqrt
from scipy.stats import t
D=np.loadtxt('sample.dat').reshape(4,4,100,16)
def rho(z):
    u=z-z.mean()
    return np.dot(u[1:],u[:-1])/np.dot(u,u)
def rhat(B):
    v=B.reshape(8,50,-1)
    return np.sqrt(.98+v.mean(1).var(0,ddof=1)/v.var(1,ddof=1).mean(0))
def fmt(x):
    return ' '.join('%.8g'%i for i in np.atleast_1d(x))
for L,V,block in zip([0,1,8,32],D,[15000,3000,1000,1000]):
    assert np.all(V[:,:,0]==L) and np.all(V[:,:,1]==np.arange(4)[:,None])
    assert np.all(V[:,:,2]==np.arange(100))
    B=V[:,:,4:12]/block
    assert np.allclose(B.sum(axis=2),1)
    N=2+3*(2*L+2)
    k=np.array([j.bit_count() for j in range(8)])
    a,b=1/(2*L+3),1/(2*L+1)
    G=(3-k)*a+k*b
    w=a**((3-k)/2)*b**(k/2)/G
    p=w/w.sum()
    expected=np.r_[p,p@(1/G),N-1]
    A=np.concatenate([B,V[:,:,[12,14]]],axis=2)
    runs=A.mean(1)
    mean=runs.mean(0);se=runs.std(0,ddof=1)/2
    assert np.all(runs[:,:8]>0)
    ss=np.r_[np.full(8,.002),.03*expected[-2],.01*expected[-1]]
    tol=np.maximum(4*se,ss);tol[-1]=ss[-1]
    ok=abs(mean-expected)<=tol
    R=rhat(A)
    signs=(-1.)**(3-k)
    target=np.log(p)@signs
    est=np.log(runs[:,:8])@signs
    u=est.mean();e=est.std(ddof=1)/2
    second=np.column_stack([runs[:,:8],V[:,:,13].mean(1),V[:,:,15].mean(1)])
    ess=100*(second-runs**2)/A.var(1,ddof=1)
    lag=np.array([[rho(c) for c in h.T] for h in A])
    print('L',L,'cells 0..7, end variance, energy')
    print('expected',fmt(expected))
    print('observed',fmt(mean),'SE',fmt(se))
    for h,row in enumerate(runs):
        print('run',h,fmt(row),'changes',int(V[h,:,3].sum()),'minESS %.5g'%min(ess[h,:9]),'maxAbsLag1 %.4g'%abs(lag[h,:9]).max())
    print('maxRhat %.6g minESS %.6g maxLag %.6g'%(max(R[:9]),ess[:,:9].min(),abs(lag[:,:9]).max()))
    print('logR expected mean SE 95half',fmt([target,u,e,t.ppf(.975,3)*e]),'individual',fmt(est))
    print('within tolerances',ok.astype(int),'matches logR',abs(u-target)<=4*e,'resolves sign',abs(u)>t.ppf(.975,3)*e,'mixing',max(R[:9])<1.1 and ess[:,:9].min()>50)
