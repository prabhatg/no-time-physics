"""Exit with causal energy transfer and retained scalar history."""
import numpy as np
from scipy.integrate import DOP853
from scipy.special import ndtr
from scipy.optimize import brentq
from decay import m,model,hub,vac,bath,temp,out
from inverse import Response
R=Response(model,m)
uvals=(.03,.1,.3,.6)
gvals=(.025,.1,.4)
widths=(0,2,4,6,8,10,12,16,20,24,32)

def sweep(grid,step=.3,gate=None,offset=None,begin=-320.):
    u,g,w=grid.T
    sigma=np.where(w==0,1.,w)
    r0=u*u
    def release(x,after):
        if gate is not None: return gate(x,r0,sigma)
        z=x/sigma
        return (r0*np.where(w>0,ndtr(-z),float(not after)),
                np.where(w>0,r0*np.exp(-.5*z*z)/(sigma*np.sqrt(2*np.pi)),0.))
    Y=4*(r0+vac[0])
    init=np.array([Y,0*u,0*u,np.full_like(u,vac[0]),0*u])
    if offset is not None: init[:2]+=offset
    z=init.ravel()
    high=init[3].copy()
    hpeak=u*0
    states=np.full((2,len(u),8),np.nan)
    for x0,x1,after in [(begin,0.,False),(0.,360.,True)]:
        if after: z.reshape(5,-1)[2]+=r0*(w==0)
        def ode(x,z):
            y,v,d,b,N=z.reshape(5,-1)
            a,j=release(x,after)
            h=hub(a+b+d,y,v)
            f=bath(b)
            return np.array([v,4*a+d+f-y-3*h*v,j-(3*h+g)*d,
                             g*d-h*(4*b-f),h]).ravel()
        prev=z.reshape(5,-1)[3]
        S=DOP853(ode,x0,z,x1,max_step=step,rtol=1.e-10*step**2,atol=1.e-14*step**2)
        while S.status=='running':
            S.step()
            y,v,d,b,N=S.y.reshape(5,-1)
            a,_=release(S.t,after)
            high=np.maximum(high,b)
            hpeak=np.maximum(hpeak,hub(a+b+d,y,v))
            for j,end in enumerate((R.i,R.f)):
                r,F,p,v0,k,_=end
                ix=np.where((prev>=r)&(b<r))[0]
                if ix.size:
                    sample=S.dense_output()
                    for i in ix:
                        x=brentq(lambda t: sample(t).reshape(5,-1)[3,i]-r,S.t_old,S.t)
                        yy,vv,dd,bb,nn=sample(x).reshape(5,-1)[:,i]
                        aa=release(x,after)[0][i]
                        e=R.energy([yy-F,vv],end)
                        states[j,i]=[x,nn,(aa+dd)/r,(yy-F-p)/k,(vv-v0)/k,e,aa/r,dd/r]
            prev=b
        assert S.status=='finished'
        z=S.y.copy()
    return np.column_stack([grid,temp(high),hpeak,states[0],states[1]])

def cuts(a):
    ok=(a[:,3]>170)&(a[:,4]<1)&(abs(a[:,18]-1)<.1)
    clean=ok&(a[:,7]<1e-6)&(a[:,10]<.05**2)
    return ok,clean

def selected(a):
    good=cuts(a)[1]
    for i in range(len(good)-1):
        if good[i] and good[i+1] and a[i,2]<a[i+1,2]:return a[i,:3]
    mask=(a[:,3]>170)&(a[:,4]<1)&(a[:,7]<1e-6)
    return a[mask][np.argmin(a[mask,10]),:3]

if __name__=='__main__':
    base=np.array([[u,g,w] for u in uvals for g in gvals for w in widths])
    out('vacuum_null',hub(.01,.04,0),4*.01-.04)
    a=sweep(base,.3)
    b=sweep(base,.15)
    out('u Gamma sigma Tmax hmax x170 N170 contamination170 q170 u170 E170 vac170 dust170 x140 N140 contamination140 q140 u140 R vac140 dust140 Rcoarse')
    for row,c in zip(b,a): out(*row,c[18])
    err=np.nanmax(abs(a[:,18]-b[:,18])/(.2+b[:,18]))
    ok,clean=cuts(b)
    out('eligible fit clean max_error',np.sum((b[:,3]>170)&(b[:,4]<1)),ok.sum(),clean.sum(),err)
    out('selected',*selected(b))
    assert err<.01
