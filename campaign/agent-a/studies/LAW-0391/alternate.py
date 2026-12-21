"""Independent conservation ODE for LAW-0391. All data from the two DESI text files."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ndtr, roots_legendre
from math import pi
H0=67.4*6.582119569e-25/3.0856775814913673e19
omega=np.array([.049,.05/(93.14*.674**2)])
masses=np.array([.938272,5e-11])
k=np.array([1e-44,1e-61])
q=3*omega*k/masses**2/H0
print('H0 and q','%.10g %.10g %.10g'%(H0,*q))
data=np.loadtxt('desi_mean.txt',dtype=str,skiprows=1)
z,y=data[:,:2].astype(float).T
tags=data[:,2]
d=(tags=='DM_over_rs'); v=(tags=='DV_over_rs')
X,indices=np.unique(-np.log1p(z),return_inverse=True)
times=np.r_[X,0.]
A=np.linalg.inv(np.loadtxt('desi_cov.txt'))
B=np.column_stack([v,np.where(v,0.,np.where(d,np.log1p(z),1/(1+z)))])
AB=A@B
W= A-AB@np.linalg.solve(B.T@AB,AB.T)
assert np.linalg.matrix_rank(W)==11
def model(fractions,stress=0,cool=False):
    # E^2=.315 exp(-3x)+.685+U. Total conservation eliminates V' entirely.
    n=len(fractions)
    b,nv=(fractions*q).T
    if cool: b,nv=-(b+nv),np.zeros(n)
    def rhs(x,l):
        Y,Z,U,D=l.reshape(4,n)
        h=np.exp(-x)
        R=1/np.sqrt(.315*h**3+.685+U)
        a,t=(0.,0.) if cool else (stress,stress) if stress else (1+1/(1+Y/omega[0]),1+1/(1+Z/omega[1]))
        return np.array([R*b-a*Y,R*nv-t*Z,-h**3*((3+a)*Y+(3+t)*Z),h*R]).ravel()
    def evolve(u):
        tt=times[::-1] if cool else times
        init=np.zeros((4,n));init[2]=u
        r=solve_ivp(rhs,[tt[0],tt[-1]],init.ravel(),method='DOP853',t_eval=tt,atol=2e-13,rtol=2e-11)
        assert r.success
        result=r.y.reshape(4,n,-1)
        return result[:,:,::-1] if cool else result
    u=np.zeros(n)
    for it in range(10):
        Y,Z,U,D=evolve(u)
        resid=U[:,-1]
        if np.max(np.abs(resid)) < 5e-12: break
        slope=1 if it==0 else np.divide(resid-r0,u-u0,out=np.ones(n),where=abs(u-u0)>1e-12)
        u0,r0=u,resid
        u=u-resid/slope
    else: raise ArithmeticError('background shooting')
    V=.685+U-(Y+Z)*np.exp(-3*times)
    E2=.685+U+.315*np.exp(-3*times)
    assert min(Y.min(),Z.min())>-1e-11 and min(V.min(),E2.min())>0
    dM=(D[:,[-1]]-D)[:,indices]
    dH=1/np.sqrt(E2[:,indices])
    return np.where(v,np.cbrt(z*dM**2*dH),np.where(d,dM,dH)),V,Y,Z
f0=model(np.zeros((1,2)))[0][0]
def scalar(u,v,P):return np.sum((u@P)*v,axis=-1)
def stats(f,P):
    L=scalar(f,f,P)**.5
    khat=scalar(f,y,P)/L**2
    residual=y-khat[:,None]*f
    chisq=scalar(residual,residual,P)
    weight=(2*pi)**.5/(16*L)*np.exp(-chisq/2)*(ndtr((38-khat)*L)-ndtr((22-khat)*L))
    shift=30*(f-f0)
    proj=shift-(scalar(shift,f0,P)/scalar(f0,f0,P))[:,None]*f0
    delta=np.sqrt(np.maximum(scalar(proj,proj,P),0))
    return weight,delta,ndtr(delta-1.644854)
Ps=[W,A]
Z0=[stats(f0[None,:],P)[0][0] for P in Ps]
print('constant Z %.10g %.10g'%tuple(Z0))
cases={'baryon':[1.,0.],'relic':[0.,1.],'both':[1.,1.],'common k':k.min()/k,'common k/m2':np.min(k/masses**2)*masses**2/k,'bath':[1.,1.]}
for name,frac in list(cases.items())+[('r1',[1.,1.]),('r2',[1.,1.])]:
    stress=int(name[1]) if name in ['r1','r2'] else 0
    f,V,Y,Z=model(np.array([frac]),stress,name=='bath')
    diff=V[0,0]-V[0,-1]
    print(name,'ΔV relRef relToday Yb Yn %.8g %.8g %.8g %.8g %.8g'%(diff,diff/.685,diff/V[0,-1],Y[0,-1],Z[0,-1]))
    if name=='both':
        for x,va in zip(times,V[0]):print('z %.3f V %.8f'% (np.expm1(-x),va))
    for p,z0 in zip(Ps,Z0):
        wt,dt,pw=stats(f,p)
        print('logBF norm power %.7g %.7g %.7g'%(np.log(wt[0]/z0),dt[0],pw[0]))
def prior(n):
    t,w=roots_legendre(n)
    t=(t+1)/2;w=w/2
    a,b=np.meshgrid(t,t**2)
    weights=np.outer(w*2*t,w).ravel()
    shape=np.column_stack([a.ravel(),b.ravel()])
    for stress in (0,1,2):
        f=model(shape,stress)[0]
        print('joint logBF',n,stress,*('%.7f'%np.log(stats(f,p)[0]@weights/z0) for p,z0 in zip(Ps,Z0)))
    for key,fac in cases.items():
        if key=='both':continue
        f=model((t**2)[:,None]*fac,cool=key=='bath')[0]
        print(key,'logBF',n,*('%.7f'%np.log(stats(f,p)[0]@(2*t*w)/z0) for p,z0 in zip(Ps,Z0)))
for n in (16,32,48):prior(n)
