"""Newton-anchored and nominal SI torque tests. Base transform from 0388."""
import numpy as np
from scipy.special import jv,roots_legendre
from scipy.interpolate import CubicSpline
from locus385 import R,P,B,D,lip
from math import sqrt,pi
Lset=[.025,.05,.1,.2,.4]
names=['cone','five','spring','pair','pole']
def interp(f):
    ell=sqrt(6)*1.05/4
    t=P([0,1])
    b,d=B,D
    coeff=[]
    for j in range(3):
        coeff.append((b,d))
        b,d=t*b.derivative()+d,t*d.derivative()
    def k(x):
        if x>256:
            # H_5 = 8π·1.08/z² + O(z^−4) from the small-volume profile
            return (1-8*pi*1.08/x**2)/ell
        x=R(float(x))
        v=[b(x)+d(x)*x.log() for b,d in coeff]
        return float(v[0]+v[1]/50+3*v[2]/100)/ell
    lz=np.linspace(-12,16,900*f)
    z=np.exp(lz)
    y=np.array([k(x) for x in z])
    return CubicSpline(lz,z*(1/y-ell))
def A(k):
    def prim(x):
        integral=1-jv(0,x)-2*jv(np.arange(2,121,2)[:,None],x).sum(axis=0)
        return x*jv(121,x)+120*integral
    return (prim(23*k)-prim(13*k))/k**2
from scipy.optimize import brentq
from scipy.special import roots_chebyu
from scipy.interpolate import PchipInterpolator
u,v,w=.562002588989,1.57077962955,.565813461845
mean=.96768751126
def calculate(f):
    five=interp(f)
    k=np.arange(2,110*f,.0625/f)
    rad=k*A(k)**2*.0625/f*(2/(23**2-13**2))**2
    dist=np.array([.1647,.0521])[:,None]+np.array([0,.014,.028])[None,:]
    def analytic(m):
        z=np.sqrt(m*m+k*k)
        return (np.exp(-dist[:,:,None]*z)*np.expm1(-.054*z)*np.expm1(-.098*z)/(.054*.098*z**3))@rad
    y0=analytic(0)
    # Numerical table in physical mass, interpolated for speed
    x=np.arange(0,100.01,.08/f)
    W=PchipInterpolator(x,np.array([analytic(t) for t in x]))
    points,weights=roots_chebyu(60*f)
    masses=np.sqrt(1.25-points)
    ww=2*weights/(3*pi*masses**2)
    assert abs(sum(ww)-1/3)<1.e-13
    def band(L):return np.einsum('i,ijk->jk',ww,W(masses/L))
    # Absolute torque assumes uniform angular openings, flat aligned annuli.
    def angular(g,depth,deg):
        beta=deg*pi/180
        removed=g-.001162*120*beta*(23**2-13**2)*depth/2
        return removed*.001*np.sinc(60*beta/pi)
    nominal=2*120*6.674e-11*1e18*angular(.65749,.054,1.4895)*angular(1.19856,.098,1.4915)
    print('Newton SI fNm and residuals',f,'%.7f %.7f %.7f %.7f'%(*list(nominal*y0[:,1]),*list(nominal*y0[:,1]-[.808,1.7113])))
    p=np.arange(.5/f,1152*f,1/f)
    C=2/(pi*f)*np.cos((dist[:,:,None]+.076)*p)*np.sinc(.027*p/pi)*np.sinc(.049*p/pi)
    # Interpolate the angular average over lateral k once on a reduced grid.
    # Combine the radial weights in bins by cubic interpolation in log(total momentum).
    step=.006/f
    N=int(9/step)+5
    interp_weights=np.zeros((2,3,N))
    for start in range(0,len(k),120):
        sl=slice(start,start+120)
        b=k[sl,None]**2+p**2
        s=np.log(b)/2/step
        j=s.astype(int)
        t=s-j
        for l,pol in [(-1,-t*(t-1)*(t-2)/6),(0,(t+1)*(t-1)*(t-2)/2),
                      (1,-(t+1)*t*(t-2)/2),(2,(t+1)*t*(t-1)/6)]:
            av=rad[sl,None]*pol/b
            for run in range(2):
                for gap in range(3):
                    interp_weights[run,gap]+=np.bincount((j+l).ravel(),weights=(av*C[run,gap]).ravel(),minlength=N)
    kk=2*np.arange(N)*step
    def signed(L):
        return interp_weights@five(np.maximum(-12,kk+2*np.log(L)))
    assert np.max(abs(interp_weights.sum(axis=2)/y0-1))<.00005
    def allmodels(L):
        return np.array([y0,signed(L),y0+band(L),y0+(w*W(sqrt(u)/L)+(1-w)*W(sqrt(v)/L))/3,y0+W(1/L)/3])
    pred=np.array([allmodels(L) for L in Lset]).transpose(1,0,2,3)
    def standardized(T):
        q=T[1,1]/y0[0,1]
        return (.808*q-1.7113)/sqrt(.0395**2+(.0107*q)**2)
    for name,signal in [('short',lambda L:y0+W(1/L)/3),('band',lambda L:y0+band(L)),('long',lambda L:y0+W(.5/L)/3)]:
        L=brentq(lambda L:standardized(signal(L))-1.96,.025,.4)
        print(name,'diagnostic crossing um %.4f'% (1000*L))
    mesh=np.geomspace(.025,5,250)
    score=np.array([standardized(signed(L)) for L in mesh])
    for a in (-1.96,1.96):
        for i in np.flatnonzero(np.diff(score>a)):
            print('five crossing',a,'um %.4f'%(1000*brentq(lambda L:standardized(signed(L))-a,mesh[i],mesh[i+1])))
    for t in Lset:
        lo,actual,mid,hi=[q/y0[:,1] for q in [W(1/t)[:,1]/3,band(t)[:,1],W(mean/t)[:,1]/3,W(.5/t)[:,1]/3]]
        assert np.all((lo<actual)&(actual<hi))
        print('L',t,'6373 short band mbar long %.8f %.8f %.8f %.8f'%(lo[1],actual[1],mid[1],hi[1]))
    return pred/y0[0],pred*nominal
low,_=calculate(1)
r,si=calculate(2)
print('max ratio change %.6g'%np.max(abs(low-r)))
for i,name in enumerate(names):
    print(name,'6276 6373 residuals fNm (anchored then SI) and 6373 pull')
    for j,L in enumerate(Lset):
        a,b=.808*r[i,j,:,1]-[.808,1.7113]
        c,d=si[i,j,:,1]-[.808,1.7113]
        print(L,'%.6f %.6f %.6f %.6f %.5f'%(a,b,c,d,b/sqrt(.0395**2+(.0107*r[i,j,1,1])**2)))
for i,err in [(1,0),(1,.05),(0,0),(2,0)]:
    q=r[:,:,1,i]
    std=np.sqrt(.0395**2+err**2+q*q*(.0107**2+err**2))
    prob=np.exp(-.5*((.808*q-1.7113)/std)**2)/std
    Z=prob.mean(axis=1)
    obs=np.array([.808,1.7113]);eps=np.sqrt(np.array([.0107,.0395])**2+err**2)
    scores=np.exp(-.5*np.sum(((si[:,:,:,i]-obs)/eps)**2,axis=2)).mean(axis=1)
    print(i,err,'anchor Z',' '.join('%.6g'%x for x in Z/Z[0]),'SI Z',' '.join('%.6g'%x for x in scores/scores[0]))
for j,L in enumerate(Lset):
    d=.808*(r[2,j,1,1]-r[3,j,1,1])
    print('spring minus pair at',L,'fNm %.8f 3 sigma error %.8f'%(d,abs(d)/3))
