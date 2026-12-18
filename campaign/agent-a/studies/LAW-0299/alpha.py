"""Conditional posterior from the parent compressed summaries. Numerical integration."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import least_squares,brentq
from scipy.integrate import quad
from scipy.special import gammaln, ndtri, gammaincinv, erfc
from scipy.stats import qmc
from cone import model,valid

families=[('flat',0,1),('flat',0,.1),('flat',0,10),('log',1e-5,1),('log',1e-4,1)]
probes=[1e-6,.0001,.001,.003,.01,.03,.09,1/3,1.,8*np.pi/3]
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
        vals=[]
        for a in probes:
            vals.append(weight@np.exp(-.5*r2/(a*a))/(a*a))
        r=np.sqrt(.5*r2)
        for name,lo,hi in families:
            if name=='flat':
                w=weight*np.sqrt(np.pi)/(2*hi*r)
                def I(a):return w@erfc(r/a)
            else:
                w=weight/(np.log(hi/lo)*r2)
                fix=w@np.exp(-.5*r2/(lo*lo))
                def I(a):return w@np.exp(-.5*r2/(a*a))-fix
            Z=I(hi)
            def quantile(p):
                return np.exp(brentq(lambda t:I(np.exp(t))-p*Z,np.log(max(lo,1e-10)),np.log(hi),xtol=1.e-9))
            vals.extend([Z,quantile(.5),quantile(.95),1-I(.03)/Z])
            if name=='flat' and hi==1:vals.append(1-I(1/3)/Z)
        return vals
    print('nodes',n,'points per component',2**power,'replicates',len(seeds),'proposal scale',scale,'reference %.7g'%Z0)
    rows=np.array([measure(k) for k in seeds])
    label=['a=%.5g'%a for a in probes]
    for name,lo,hi in families:
        label+=['%s %.5g %.5g %s'%(name,lo,hi,key) for key in ('BF','median','upper95','P>.03')]
        if name=='flat' and hi==1:label.append('flat 0 1 P>1/3')
    avg=rows.mean(0)
    se=rows.std(0,ddof=1)/np.sqrt(len(rows))
    for k,z,e in zip(label,avg,se):
        print('%s %.5g se %.2g'%(k,z,e))
    return avg,se
if __name__=='__main__':
    a,e=integrate(16,10,range(299020,299026),1.45)
    b,f=integrate(32,11,range(299000,299010),1.1)
    print('max absolute batch shift in standard errors %.3g'%np.max(np.abs(a-b)/np.hypot(e,f)))
