from math import pi,sqrt
import numpy as np
from scipy.integrate import solve_ivp
def run(e,k,m,tol,raw=False):
    def eq(a,y):
        p=1+sqrt(e)*np.cos(a)
        u,v,x,y0=y[:-1].reshape(4,-1)
        q=k*k+(m/9059.32)**2*sqrt(p)
        return p**(-.75)*np.append(np.array([x,y0,-q*u,-q*v]).ravel(),1.)
    state=np.append(np.outer([1.,0.,0.,1.],np.ones_like(k)).ravel(),0.)
    sol=solve_ivp(eq,[0,pi],state,method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    u,v,x,y=sol.y[:-1,-1].reshape(4,-1)
    err=np.max(abs(u*y-x*v-1))
    assert err<1e-7
    if raw:return np.array([u,v,x,y]),sol.y[-1,-1]
    tr=2+4*v*x
    return tr,np.arccosh(np.maximum(1,abs(tr)/2))/(2*sol.y[-1,-1])
def show(label,*a):print(label,*['%.9g'%v for v in a])
for e in [.5,.99]:
    for m in [1100,30000,100000]:
        k=np.arange(151)/100.
        tr,mu=run(e,k,m,2e-10)
        j=np.argmax(abs(tr))
        show('coarse e m n_growth k trace mu',e,m,np.sum(mu>0),k[j],tr[j],mu[j])
        k=np.linspace(max(0,k[j]-.01),min(1.5,k[j]+.01),201)
        tr,mu=run(e,k,m,1e-10)
        a,b=run(e,k,m,2e-12)
        assert max(abs(a-tr))<1e-6
        j=np.argmax(abs(a))
        show('fine e m k trace mu',e,m,k[j],a[j],b[j])

for e in [.5,.99]:
    for m in [1100,30000,100000]:
        k=np.arange(151)/100.
        vals,h=run(e,k,m,1e-11,True)
        iv,j=np.where(vals[:,1:]*vals[:,:-1]<0)
        if not len(iv):continue
        def roots(tol):
            lo=k[j].copy()
            hi=k[j+1].copy()
            sg=vals[iv,j]
            idx=np.arange(len(sg))
            for l in range(33):
                t=(lo+hi)/2
                out,h=run(e,t,m,tol,True)
                match=out[iv,idx]*sg>0
                lo[match]=t[match];hi[~match]=t[~match]
            return (lo+hi)/2
        a=roots(1e-10);b=roots(1e-12)
        # Classify nearby edges with cancellation-resistant half-turn products
        order=np.argsort(b)
        err=abs(a-b)+2e-12
        for i,jj in zip(order[:-1],order[1:]):
            if iv[i]+iv[jj]!=3 or b[jj]-b[i]>.08:continue
            mid=(b[i]+b[jj])/2
            mat,h=run(e,np.array([mid]),m,1e-12,True)
            u,v,x,y=mat[:,0]
            rate=np.arcsinh(np.sqrt(max(0.,-u*y,x*v)))/h
            show('e m edges width error rate',e,m,b[i],b[jj],b[jj]-b[i],err[i]+err[jj],rate)
