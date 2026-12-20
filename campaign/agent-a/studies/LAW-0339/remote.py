"""Analytic and independent pointwise tests for the signed operator."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import subprocess,tempfile
import numpy as np
from scipy.special import roots_legendre,exp1,expit
import mpmath as mp
from pathlib import Path

def quad(n,a,b):
    x,w=roots_legendre(n)
    return a+(x+1)*(b-a)/2,w*(b-a)/2
def J(t):return expit(1/(1-t)-1/t)
def bump(n):
    out=[]
    for a,b in [(.5,.5625),(.5625,.6875),(.6875,.75)]:
        u,w=quad(n,a,b)
        v=J(16*u-8) if a==.5 else J(12-16*u) if b==.75 else np.ones(n)
        out.append([sum(w*v/u),sum(w*v*v/u)])
    return np.sum(out,axis=0)
def local(n,d):
    t,w=quad(n,0,1)
    # cutoff survival mixture density J'
    w=w*J(t)*(1-J(t))*(1/t**2+1/(1-t)**2)
    assert abs(sum(w)-1)<1e-8
    z=d*np.outer((t+1)/8,(t+1)/8)
    c=np.log(z)+np.euler_gamma-1+exp1(z)+np.exp(-z)
    y=z/2
    s=(1+y+y*y)*np.exp(-y)-1
    return np.array([w@s@w/d,w@c@w/d])
def avg(v):
    v=v.reshape(32,-1).mean(axis=1)
    return v.mean(),v.std(ddof=1)/np.sqrt(32)
def assess(label,v,target):
    mu,se=avg(v)
    print(label,'mean se predicted z','%.9g %.8g %.9g %.5g'%(mu,se,target,(mu-target)/se))
    return abs(mu-target)<4*se
def cv(e):return 6*e/(2-e)**5

with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'remote'
    subprocess.run(['g++','-O3','-ffp-contract=off','-std=c++17','remote.cpp','-o',exe],check=True)
    with open('remote.dat','w') as out:subprocess.run([exe],stdout=out,check=True)
data=np.loadtxt('remote.dat')
A,B=bump(192)
err=np.max(abs(bump(96)-[A,B]))
print('bump integrals first second doubling','%.12g %.12g %.4g'%(A,B,err))
assert err<1e-6
w,c=data[data[:,0]==0,2:].T
assert len(w)==32768
g=1-np.exp(-.25)
print('strip missing L2 upper','%.5g'%np.sqrt(100*.25*(.5/g+.5/g**2)*np.exp(-g*256)))
tests=[assess('signed',w,0),assess('signed square',w*w,cv(.5)*B),assess('cover',c,A),
       assess('cover square',c*c,B+A*A),assess('signed x cover',w*c,.5*B)]
print('absolute signed quantiles 05 25 50 75 95',*[f'{x:.7g}' for x in np.quantile(abs(w),[.05,.25,.5,.75,.95])])
for label,v in [('positive',w>0),('negative',w<0),('over 0.1',abs(w)>.1)]:
    p,se=avg(v);print(label,'%.7g se %.7g'%(p,se));tests.append(p>.05)
for d in [4096,16384,65536]:
    fields=data[data[:,0]==d,2:].T
    assert len(fields[0])==1024
    L=local(192,d)
    assert np.max(abs(local(96,d)/L-1))<1.e-6
    print('density',d,'signed calibrated remote rms, cover mean','%.8g %.8g'%(np.sqrt(cv(.5)*B)/abs(L[0]),A/L[1]))
    for name,f,m in zip(['signed','cover'],fields,L):
        tests.append(assess(name+' local',f/m,1))
        print('local sd and opposite fraction','%.7g %.7g'%(np.std(f/m,ddof=1),np.mean(f/m<0)))
print('individual gates',tests.count(True),'of',len(tests))
mp.mp.dps=40
for z in [28,48,80]:
    r=mp.mpf(2)**(z//4);e=r**(-3)
    # Polynomial controls. J(p)=Γ(p+1)p(p−1)/2. Exponentially suppressed tail retained.
    tail=mp.quad(lambda x:x*x*(1-2*x+x*x/2)*mp.exp(-x)*mp.log(x/r),[r,mp.inf])
    vals=[1-r*(r-1)*mp.exp(-r),-r**2*mp.exp(-r),-r**2*mp.exp(-r),
          1-(1+r+r*r)*mp.exp(-r),-2/r*(2*mp.log(r)-6+2*mp.euler+tail)]
    print('rho 2^',z,'mean on 1 u v uv u²v²',*[mp.nstr(x,8) for x in vals])
    inflation=r/8
    bound=2*r*mp.sqrt(cv(e)*B)
    # Sharper tail estimate uses E S² on y≥rho/8 and gamma≥.4e.
    excess=2*r*mp.sqrt(100*(.5*e/.4+.5/.4**2)*mp.exp(-r/40))
    print('fixed mass constant leading, calibrated strip rms, cutoff error upper',*[mp.nstr(x,8) for x in (inflation,bound,excess)])
    if z==80:
        assert max(abs(x-y) for x,y in zip(vals,[1,0,0,1,0]))<.001
        assert bound+excess<.001
