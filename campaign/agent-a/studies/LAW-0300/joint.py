"""Conditional posterior from the parent compressed summaries. Numerical integration."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import least_squares,brentq
from scipy.integrate import quad
from scipy.special import gammaln, ndtri, gammaincinv, erfc
from scipy.stats import qmc
from scipy.special import exp1
import sys
from pathlib import Path
from cone import model,valid
AMP=8*np.pi/3
def integrate(n,power,seeds,scale):
    cone,res=model(n)
    def constant(b):
        y=res(np.array([[b,0.,0.]]))[0]
        return np.exp(-y@y/2)/.3
    Z0=quad(constant,.55,.85,points=[.674],epsabs=1.e-13)[0]
    def prior(x):
        b,X,Y=x.T
        v,w=cone(b[:,None],X[:,None])
        sx=X*np.sqrt(v)
        sy=(Y*w-X*v)/np.sqrt(w-v)
        return sx,sy,w*np.sqrt(v/(w-v))
    # Cubic correction to b as a function only of X and Y to follow the
    # narrow acoustic likelihood. Unit Jacobian, proposal construction only.
    X,Y=np.meshgrid(np.arange(-.2,.201,.05),np.arange(-.1,.101,.025))
    x,y=X.ravel(),Y.ravel()
    a=np.full_like(x,.674)
    for _ in range(5):
        f=res(np.column_stack((a,x,y)))[:,-1]
        h=res(np.column_stack((a+1e-6,x,y)))[:,-1]
        a-=f*1e-6/(h-f)
    powers=[(i,j) for i in range(4) for j in range(4-i)]
    coeff=np.linalg.lstsq(np.column_stack([x**i*y**j for i,j in powers]),a,rcond=None)[0]
    def shift(x):
        p=x.copy()
        p[:,0]+=sum(c*x[:,1]**i*x[:,2]**j for c,(i,j) in zip(coeff,powers) if i+j>1)
        return p
    anchors=np.r_[np.logspace(-6,-1,11),1.]
    nu=6
    components=[]
    for a in anchors:
        def f(t):
            b,X,Y=t
            x=shift(t[None])
            u,v,_=prior(x)
            return np.r_[res(x)[0],u[0]/a,v[0]/a]
        opt=least_squares(f,[.674,0,0],ftol=1e-10,xtol=1e-11)
        assert opt.success
        L=scale*np.linalg.cholesky(np.linalg.inv(opt.jac.T@opt.jac))
        const=np.exp(gammaln((nu+3)/2)-gammaln(nu/2))/(nu*np.pi)**1.5/np.linalg.det(L)
        components.append((opt.x,L,np.linalg.inv(L),const))
    def measure(seed):
        pieces=[]
        for i,(o,L,_,_) in enumerate(components):
            z=qmc.Sobol(d=4,scramble=True,seed=seed+1000*i).random_base2(power)
            y=ndtri(z[:,:3])*np.sqrt(nu/(2*gammaincinv(nu/2,z[:,3:4])))
            pieces.append(o+y@L.T)
        x=np.concatenate(pieces)
        draws=len(x)
        x=x[valid(shift(x))]
        q=np.zeros(len(x))
        for o,_,A,c in components:
            d=(x-o)@A.T
            q+=c*(1+(d*d).sum(1)/nu)**(-(nu+3)/2)/len(components)
        x=shift(x)
        u,v,jac=prior(x)
        f=res(x)
        weight=jac*np.exp(-(f*f).sum(1)/2)/(.3*2*np.pi*Z0*q*draws)
        r2=u*u+v*v
        assert r2.min()>0
        vals=[weight@np.exp(-.5*r2/AMP**2)/AMP**2]
        for kind in ("uniform","log"):
            low=1e-10 if kind=="log" else 0
            c=.5*r2/AMP**2
            if kind=="uniform":
                def I(f): return weight@exp1(c/f)/AMP**2
            else:
                w=weight/(r2*np.log(1/low))
                base=w@np.exp(-c/low)
                def I(f): return w@np.exp(-c/f)-base
            Z=I(1.)
            def quantile(p):
                return np.exp(brentq(lambda t:I(np.exp(t))-p*Z,np.log(max(low,1e-19)),0.))
            vals.extend([Z,quantile(.5),quantile(.95)])
        return vals
    rows=np.array([measure(k) for k in seeds])
    print("nodes",n,"power",power,"seeds",len(seeds),"Z0 %.7g"%Z0)
    for key,x in zip(("P","flat BF","flat median","flat upper95","log BF","log median","log upper95"),rows.T):
        print(key,"%.6g se %.2g"%(x.mean(),x.std(ddof=1)/np.sqrt(len(x))))
if __name__=="__main__":
    integrate(16,10,range(300020,300026),1.45)
    integrate(32,11,range(300000,300010),1.1)
    M=1.22e19
    C=(8/9)/(240*M**4)
    print("GeV^-4 gamma |C| %.5g universal neutrino |C|/2 %.5g"%(C,C/2))
    print("LHAASO proxy %.5g IceCube off-diagonal if full-sized %.5g"%
          (C*(1.4e6)**6/(4*.000511**2),C/2/1.4e-45))
    print("D4 rms amplitude slope %.6g locked lower %.6g"%
          (AMP*np.pi/6/np.sqrt(12*np.pi/24),AMP*np.sqrt(2)/(4*np.pi*np.sqrt(np.pi/24))))
    print("uniform, log alpha limits mapped to f %.5g %.5g"%
          ((.14162/AMP)**2,(.008027/AMP)**2))
    L=1e55
    tail=100/1e40
    anti=2*(1e20+1e10)*6/np.pi/L/(1-1/L)**3
    print("R score upper envelope %.5g"%((tail+anti+np.exp(-1000))/1e-4))
    tb=np.log1p(.295)
    dv=2997.92458/147.05*np.cbrt(.295*1.295**2*np.sqrt(2*tb))/1000
    assert dv<.1 and ((7.942-.1)/.075)**2/2>1000
