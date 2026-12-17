import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import simpson
from pathlib import Path
def row(tag,*x):print(tag,*('%.8g'%y for y in x))
def rms(x):return np.mean(x*x)**.5
def model(t,pars):
    Z,f,d=pars
    return Z*np.sin(t*f)/f*np.exp(-t*d)
def read(tag):return np.loadtxt(tag+'.trace').T
def fit(tag):
    n,L,k=np.loadtxt(tag+'.par')
    t,x,v,u,p,a,r,q,norm=read(tag)
    assert max(abs(norm-1))<1e-10 and abs(v[0]-1)<1e-10 and x[0]==0
    K=2*n/L*np.sin(np.pi*k/n)
    w=np.hypot(1,K)
    b=t<=32
    def project(T):
        res=least_squares(lambda par:model(t[T],par)-x[T],(1,w,.001),bounds=([0,.5*w,-.1],[3,1.5*w,.2]))
        return res.x
    Z,f,d=par=project(b)
    residual=model(t,par)-x
    ratio=lambda m:rms(residual[m])/rms(x[m])
    err=ratio(~b)
    free=rms(x-model(t,[1,w,0]))/rms(x)
    good=err<.1 and abs(Z-1)<.1 and abs(f*f-K*K-1)<.1
    if tag.startswith('vac'):assert free<.001 and good
    row(tag,K,Z,f,d,f*f-K*K,ratio(b),err,free,a[~b].sum()/(a[~b]+r[~b]).sum(),max(abs(q-q[0])),int(good))
print('tag k Z omega gamma mass2 train held free tangent_angle charge_drift pass')
for path in sorted(Path('.').glob('*k*.par')):fit(path.stem)
fit('half')
x=read('base640k3')[1]
for tag,e in [('',1e-5),('2',5e-6)]:
    delta=(read('plus'+tag)[3]-read('minus'+tag)[3])/(2*e)
    row('fd'+tag,rms(delta-x)/rms(x))
    assert rms(delta-x)<1e-4*rms(x)
row('half_change',rms(read('half')[1]-x)/rms(x))
print('tag J0 J64 diff work_angle work_self balance_error coarse_error E_drift w Renergy_diff correlation32 correlation64 dJ0')
for path in sorted(Path('.').glob('*.flow')):
    t,j,a,b,E,w,er,re,im,*_=np.loadtxt(path).T
    def integ(z):return simpson(z,x=t)
    C=abs(re+1j*im)
    delta=j[-1]-j[0]
    row(path.stem,j[0],j[-1],delta,integ(a),integ(b),delta-integ(a+b),delta-simpson((a+b)[::2],x=t[::2]),max(abs(E/E[0]-1)),integ(w)/64,er[-1]-er[0],C[128],C[-1],a[0]+b[0])
