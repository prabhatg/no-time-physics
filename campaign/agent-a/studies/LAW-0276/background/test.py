"""Unforced canonical pair. Gaussian B integration adapted from LAW-0275 signed/score.py."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import log_ndtr,roots_legendre,logsumexp
from flint import arb,ctx
import constraints as ext
ctx.prec=160
R=1/3400
z,m,dm,h,dh,r=np.loadtxt('pairs.dat').T
y=np.stack([m,h],axis=1)
W=np.array([np.linalg.inv([[x*x,p*x*t],[p*x*t,t*t]]) for x,t,p in zip(dm,dh,r)])
markers=np.array([.5,1.,2.33])
zs=np.r_[z,ext.z,ext.zstar,markers,0]
zz,back=np.unique(zs,return_inverse=True)
def solve(o,mu,strict=False):
    start=np.log(1.e-8)
    target=1-o*(1+R)
    X=np.sqrt(target)*(1+.10*mu**2)
    Z=np.zeros_like(o)
    def ode(t,A):
        x,b,p,q,D=A.reshape(5,-1)
        g=np.exp(-t)
        inv=1/np.sqrt(o*g**3*(1+R*g)+x*x+b*b)
        v=mu*inv
        de=(x*p+b*q)*inv**2
        return np.array([-v*b,v*x-3*b,-v*(q-b*de),v*(p-x*de)-3*q,g*inv]).ravel()
    for j in range(8):
        state=np.array([X,Z,Z+1,Z,Z]).ravel()
        k=solve_ivp(ode,(start,0.),state,method="DOP853",t_eval=-np.log1p(zz[::-1]),
                    rtol=1e-11 if strict else 1e-9,atol=1e-14 if strict else 1e-12,max_step=.27 if strict else .55)
        assert k.success
        x,b,p,q,D=k.y.reshape(5,len(o),-1)[:,:,::-1]
        err=x[:,0]**2+b[:,0]**2-target
        if max(abs(err))<2e-11:break
        X-=err/(2*(x[:,0]*p[:,0]+b[:,0]*q[:,0]))
    assert max(abs(err))<2e-11 and np.min(x)>0
    g=1+zz
    E=np.sqrt(o[:,None]*g**3*(1+R*g)+x*x+b*b)
    return E[:,back],(D[:,0:1]-D)[:,back],X,x[:,0],b[:,0]
def loss(E,D,k,mode,lo,hi):
    t=np.stack([D[:,:k],1/E[:,:k]],axis=2);i=W[:k];d=y[:k]
    aa=np.einsum('nji,jik,njk->n',t,i,t)
    ab=np.einsum('nji,jik,jk->n',t,i,d)
    if mode==2:
        b0,sd=ext.cmb_distance(D[:,12])
        aa+=1/sd**2;ab+=b0/sd**2
    b=ab/aa;v=d-b[:,None,None]*t
    x=np.einsum('nji,jik,njk->n',v,i,v)
    if mode>0:x-=2*ext.sn(E[:,6:12])
    if mode==2:x+=((b-b0)/sd)**2
    u=(lo-b)*np.sqrt(aa);v=(hi-b)*np.sqrt(aa)
    L=np.where(u>0,-v,u);U=np.where(u>0,-u,v)
    p0=log_ndtr(U)
    return p0+np.log(-np.expm1(log_ndtr(L)-p0))+.5*np.log(2*np.pi/aa)-np.log(hi-lo)-x/2
def run(prior,strict):
    a,b,l,h=prior
    grid,w=roots_legendre(360 if strict else 220)
    m,v=roots_legendre(14 if strict else 9)
    o=a+(b-a)*(1+grid)/2
    M=np.r_[0,(m+1)/2,(m+1)/10]
    X=[]
    for u in M:
        E,D,*_=solve(o,0*o+u,strict)
        X.append([logsumexp(loss(E,D,k,mode,l,h),b=w/2) for k,mode in [(5,0),(6,0),(6,1),(6,2)]])
    U=np.array(X[0])
    r=logsumexp(np.array(X[1:]).reshape(2,len(v),4),axis=1,b=v[:,None]/2)-U
    return np.array([U,r[0],r[1]])
def out(t,*args):
    print(t,*['%.8g'%i for i in args])
mus=np.array([0.,.1,.2,.5,1.])
o=.3
E,D,X,x,b=solve(np.full_like(mus,o),mus,True)
for i,u in enumerate(mus):
    out("mu sigma_i/M w0 q0 y²",u,np.sqrt(6)*X[i]/u if u else np.inf,-1+2*b[i]**2/(b[i]**2+x[i]**2),-1+1.5*o+2*o*R+3*b[i]**2,b[i]**2)
    out("drift",*(1+markers-E[i,13:16]))
    out("DM",*D[i,13:16])
    assert np.all(E[i,13:16]>=E[0,13:16]) and np.all(D[i,13:16]<=D[0,13:16])
for p in [(.15,.5,20,40),(.1,.6,15,45)]:
    coarse=run(p,False);fine=run(p,True)
    print("prior",p)
    for n,line in zip(["U logZ","mu<=1 rel","mu<=.2 rel"],fine):
        out(n+" train all SN joint reserve",*line,line[1]-line[0])
    delta=np.max(abs(fine-coarse))
    out('max logZ difference',delta)
    assert delta<.002
