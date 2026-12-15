"""Usage: python witness.py PATH_TO_DECODED_t182_FOLDER"""
import numpy as np
import sys
from pathlib import Path
base=Path(sys.argv[1])
raw=np.vstack([np.loadtxt(base/(name+'.fields')) for name in ['2601','2611']])
weights=np.exp(raw[:,2]-raw[:,2].max())
mat=np.loadtxt(base/'moments')
assert np.max(abs(mat[:,::3]-raw[:,3:17]))<1e-8
def stats(X,n):
    y=X*weights[:,None]
    mu=y.sum(0)/weights.sum()
    loo=(y.sum(0)-y.reshape(-1,n,X.shape[1]).sum(1))/(weights.sum()-weights.reshape(-1,n).sum(1))[:,None]
    return mu,np.cov(loo.T,ddof=0)*(len(loo)-1)
def samples(i):
    U=raw[:,17+6*i:23+6*i]
    V=raw[:,35+6*i:41+6*i]
    for name,z in [('L',U),('R',V),('average',(U+V)/2)]:
        for n in [16,32]:yield name,n,*stats(z,n)
print('axial low bin .55, marginal / projected at 3 errors')
for b in [0,4,3]:
    p=np.polynomial.Polynomial([-5/3,1])**2
    if b:p*=np.polynomial.Polynomial([-b,1])**2
    h=p.convert(kind=np.polynomial.Chebyshev).coef
    v=np.pad(h,(0,6-len(h)))[::-1]
    if b==0:ax=v
    c=p(np.cosh(.55))/np.cosh(5*.55)
    for name,n,mu,C in samples(1):
        sd=np.sqrt(np.diag(C))
        den=(mu[0]-3*sd[0])*c
        print(b,name,n,'%.8f %.8f'%((v@mu+3*abs(v)@sd)/den,(v@mu+3*np.sqrt(v@C@v))/den))
def matter(i,x,w):
    assert min(w)>0 and min(x)>0 and max(x)<1
    t=np.arange(1,7)[:,None]
    x=np.array(x)
    prediction=((x**t+x**(12-t))/(x+x**11))@w
    score=projection=0
    for name,n,mu,C in samples(i):
        score=max(score,max(abs(prediction-mu)/np.sqrt(np.diag(C))))
        if i==1:projection=max(projection,abs(ax@(prediction-mu))/np.sqrt(ax@C@ax))
    print('charge',i,'last fraction %.9f, max marginal %.5f, projection %.5f'%(w[-1]/sum(w),score,projection))
    assert score<3
    return -np.log(max(x)),projection
print('exploratory explicit witnesses')
for f,x,w in [(.001,[.332,.333],[.110096919765,.137905040616]),(.0001,[.19,.333,.334],[.002003932512,.002829401066,.243272179067])]:
    e,q=matter(1,x+[.6],w+[sum(w)*f/(1-f)])
    assert (q>3)==(f>.0001)
E=[]
for i,(x,w) in enumerate([
    ([.24,.461,.462],[.003126632201,.251765382151,.165672374732]),
    ([.19,.318,.319,.335],[.002426941835,.001280566086,.011093792044,.233349419470]),
    ([.118,.212,.271],[.000904644170,.001866522162,.166968286663])]):
    e,q=matter(i,x,w)
    E.append(e)
    assert q<3
print('charge thresholds',' '.join('%.7f'%e for e in E))
t=np.arange(7)
image=lambda a:np.cosh((6-t)*a)/np.cosh(6*a)
for i in [0,1]:
    X=mat[:,i*21:(i+1)*21]
    for scale in [1.,1.24]:
        low=scale*np.sqrt(E[i+1]**2-E[0]**2)
        high=max(low,[.94,1.35][i])
        score=0
        for n in [16,32]:
            mu,C=stats(X,n)
            assert mu[0]>0 and mu[0]*mu[2]>mu[1]**2
            G=np.outer(.10*image(low)+.90*image(high),mu[:3])
            score=max(score,max(abs(G.ravel()-mu)/np.sqrt(np.diag(C))))
        print('field',i,'E %.7f high %.7f R %.7f max marginal %.5f'%(low,high,1/scale,score))
        assert score<3
