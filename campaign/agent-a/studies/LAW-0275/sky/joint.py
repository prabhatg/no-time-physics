"""Homogeneous model competition. Continuous B integrated analytically at every node."""
from flint import arb as R,ctx
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq,minimize_scalar
import numpy as np
ctx.prec=210
def say(tag,*args):
    print(tag,*[a.str(9) if isinstance(a,R) else '%.9g'%a if isinstance(a,float) else a for a in args])
z,dm,em,dh,eh,rho=np.loadtxt('pairs.dat').T
assert sum(z>=1.5)==1
data=np.array([dm,dh]).T
inv=np.array([np.linalg.inv([[x*x,x*y*p],[x*y*p,y*y]]) for x,y,p in zip(em,eh,rho)])
def integrated(a,b,x,l,u):
    # input binary64 conditional on numerical distances
    h=(R(float(a))/2).sqrt()
    return ((-R(float(x))/2).exp()*R.pi().sqrt()/(2*h*(u-l))
            *((h*(u-R(float(b)))).erf()-(h*(l-R(float(b)))).erf()))
from scipy.interpolate import CubicSpline
from functools import lru_cache
v=np.arange(4)*.5+4.5
ratio=np.sqrt(v.prod()/1680.)
@lru_cache(maxsize=4)
def rule(n):return roots_legendre(n)
def state(ell,u,f):
    # final axis indexes u0..u3
    c2=np.prod(u,axis=-1)*(f*f/1680)
    d2=np.exp(6*ell)
    X=(c2+d2)/(np.sqrt(c2+(1-c2)*d2)+d2)
    n=1.5*(1-X)+u[...,3]/4*c2/X
    return X,n
class Flow:
    def __init__(self,f,res):
        self.f=f
        if not f:return
        def slope(t,u):
            X,n=state(t,u,f)
            return u*(n-1+np.array([4,*u[:3]])-u)
        grid=np.linspace(-10,1.3,3000*res)
        sol=solve_ivp(slope,[grid[0],grid[-1]],v,method='DOP853',atol=1e-13,rtol=2e-12,max_step=.09/res,t_eval=grid)
        assert sol.success
        x,_=state(grid,sol.y.T,f)
        use=np.r_[False,np.diff(x)>2e-14] & (grid>-6)
        assert (np.diff(x[use])>0).all()
        self.t=CubicSpline(x[use],grid[use])
        self.s=CubicSpline(grid,sol.y.T)
    def invE(self,o,z):
        if not self.f:return (1+o*((1+z)**3-1))**(-.5)
        t=self.t(1-o)-np.log1p(z)
        u=self.s(t)
        return np.sqrt((1-state(t,u,self.f)[0])/o/(1+z)**3)
    def template(self,o,ng):
        g,w=rule(ng)
        radial=self.invE(o[:,None],z)
        tran=self.invE(o[:,None,None],z[:,None]*(g+1)/2)@w*z/2
        assert np.max(abs(self.invE(o,0)-1))<2.e-7
        return np.stack([tran,radial],axis=2)
def profile(model,prior,no,ng):
    lo,hi,L,U=prior
    hi=min(hi,1-ratio*model.f)
    g,w=rule(no)
    o=lo+(g+1)*(hi-lo)/2
    p=model.template(o,ng)
    out=[]
    for nc in [5,6]:
        r=p[:,:nc];i=inv[:nc];d=data[:nc]
        a=np.einsum('nji,jik,njk->n',r,i,r)
        b=np.einsum('nji,jik,jk->n',r,i,d)/a
        v=d-r*b[:,None,None]
        chi=np.einsum('nji,jik,njk->n',v,i,v)
        vals=[integrated(aa,bb,cc,L,U)*R(float(ww))/2 for aa,bb,cc,ww in zip(a,b,chi,w)]
        out.append(sum(vals))
    return np.array(out,dtype=object),hi-lo
priors=[(.15,.5,20,40),(.1,.6,15,45)]
def run(res):
    no,nf,ng=[(96,16,20),(176,32,32),(264,56,48)][res-1]
    result=[]
    for prior in priors:
        ref=profile(Flow(0,res),prior,no,ng)[0]
        say('U prior log scores',prior,*[a.log() for a in ref])
        tot,glob=np.array([R(0),R(0)],dtype=object),np.array([R(0),R(0)],dtype=object)
        area=0.
        cuts=[0,.1,(1-prior[1])/ratio,1.]
        for left,right in zip(cuts,cuts[1:]):
            g,w=rule(nf)
            for f,weight in zip(left+(g+1)*(right-left)/2,w*(right-left)/2):
                score,width=profile(Flow(f,res),prior,no,ng)
                tot+=score*R(float(weight))
                glob+=score*R(float(weight*width))
                area+=weight*width
            if right in [.1,1.]:
                for i,t in enumerate([tot/right,glob/area]):
                    a,b=[h.log() for h in t/ref]
                    say('relative log Z train, all, conditional reserve',res,right,'joint' if i else 'conditional',a,b,b-a)
                    result.extend([float(a),float(b),float(b-a)])
    return np.array(result)
def direct():
    for f in [.02,.4,.94]:
        m=Flow(f,2)
        o=.3
        t=m.t(1-o);u=m.s(t);x,n=state(t,u,f)
        b=o*np.exp(3*t)
        # direct past cone with a=y² and nested independent Gauss rules
        def volume(N):
            h,w=rule(N)
            y=(h+1)/2
            s=y[:,None]+(1-y[:,None])*y
            def invE(y):
                ell=t+2*np.log(y)
                om=1-state(np.maximum(ell,-10.),m.s(np.maximum(ell,-10.)),f)[0]
                return y**3*np.sqrt(om/o)
            radius=(1-y)*((invE(s)/s**3)@w)
            return 4*np.pi/3*(w@(y**5*invE(y)*radius**3))
        V=8*np.pi/u.prod()
        v1=volume(48);v2=volume(96)
        assert abs(v2/V-1)<2e-8 and abs(np.sqrt(b*b+f*f*u.prod()/1680.)+o-1)<2e-9
        say('f omega b q0 V4 direct48 direct96',f,o,b,n-1,V,v1,v2)
        say('DM DH incl reserved per B',*m.template(np.array([o]),36).flatten())
if __name__=='__main__':
    direct()
    a=run(1);b=run(2)
    print('resolution delta', '%.2g'%max(abs(a-b)))
    assert max(abs(a-b))<1.e-3
