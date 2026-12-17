"""Fixed seed adaptive volume increment, 2026. Python 3.12 + NumPy."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
D=np.loadtxt('desi.txt',usecols=(1,2,3,4,5,6))
z,dm,sm,dh,sh,r=D.T
edges=np.r_[1099,z[::-1],.12,0.]
def score(E,chi):
    f=E*chi
    return np.sum((dm-f*dh)**2/(sm**2+(f*sh)**2-2*f*r*sm*sh),axis=-1)
def M(z):return (1+z)**3*(.3+.00009*(1+z))
def grid(k):
    return [np.expm1(np.linspace(np.log1p(v),np.log1p(w),k*(1 if j else 32)+1)) for j,(v,w) in enumerate(zip(edges,edges[1:]))]
def control(k):
    zz=np.unique(np.round(np.concatenate(grid(k)[1:]),13))
    ee=np.sqrt(M(zz)+.69991)
    return score(np.sqrt(M(z)+.69991),np.interp(z,zz,np.r_[0,np.cumsum(np.diff(zz)*.5*(1/ee[1:]+1/ee[:-1]))]))
def cone():
    # radiation+dust history a(eta)=sqrt(Or)*eta+Om*eta**2/4
    eta=2*(np.sqrt(.00009+.3/1100)-np.sqrt(.00009))/.3
    u,w=leggauss(8)
    t=(1+u)*eta/2
    a=math.sqrt(.00009)*t+.3*t*t/4
    return [np.sum(a**4*w*eta/2*(eta-t)**k) for k in range(4)]
def shell(x,h,B,xi,zeta,b):
    # Returns the increment to the integrated mark A where D=A/(3b^2).
    # Exact conditional law from a jointly Gaussian Ito integral with the step B.
    # The same zeta is reused between arms as a variance control, not a physical link.
    if b==0:
        return h*(B+np.sqrt(h)*(.5*xi+zeta/np.sqrt(12)))
    t=h/b
    J=-np.expm1(-t)
    m=J/t
    v=m*((1+np.exp(-t))/2-m)
    small=t<.001
    y=t[small]
    v[small]=y*y*(1-y+17*y*y/30)/12
    q=m-np.exp(-t)
    q[small]=y*(.5+y*(-1/3+y*(1/8-y/30)))
    assert np.all(v>=0)
    return np.exp(-x/b)*b*(B*J+np.sqrt(h)*(q*xi+np.sqrt(v)*zeta))
def run(b,k,n):
    rng=np.random.Generator(np.random.PCG64(240000+k))
    ids=np.arange(n)
    m0,m1,m2,m3=[np.full(n,v) for v in cone()]
    x=m3*(4*math.pi/3)
    B=np.zeros(n)
    A=np.zeros(n)
    s=np.zeros(n)
    E=np.zeros((n,len(edges)))
    chi=E.copy()
    dark=E.copy()
    weak=np.ones(n,dtype=bool)
    def update(x,h):
        nonlocal A,B
        xi=rng.standard_normal(n)[ids]
        zeta=rng.standard_normal(n)[ids]
        if b>=0:A+=shell(x,h,B,xi,zeta,b)
        B+=np.sqrt(h)*xi
        return B/(3*(x+h)) if b<0 else (A/(3*b*b) if b else A/np.sqrt(3)/(x+h)**2)
    d=update(0,x)
    def nec():
        if b>0:weak[ids]&=B<=0
        if b==0:weak[ids]&=B*x<=2*A
    nec()
    e=M(1099)+d
    failed=[]
    for panel,zz in enumerate(grid(k)):
        initial=len(ids)
        for u,v in zip(zz,zz[1:]):
            keep=e>0
            assert np.isfinite(e).all()
            if not keep.all():
                ids,m0,m1,m2,m3,B,A,x,s,d,e=(obj[keep] for obj in (ids,m0,m1,m2,m3,B,A,x,s,d,e))
            if ids.size==0: break
            h=(u-v)/np.sqrt(e)
            shell0=h/((1+u)*(1+v))**2
            # Compute dx from a positive increment directly.
            dm3=h*(3*m2+h*(3*m1+h*(m0+.25*shell0)))
            dx=(4*math.pi/3)*dm3
            m2+=h*(2*m1+h*(m0+shell0/3))
            m1+=h*(m0+shell0/2)
            m0+=shell0
            d=update(x,dx)
            x+=dx
            nec()
            enew=M(v)+d
            # trapezoidal distance within the observational range
            if panel:
                s+=.5*h+.5*(u-v)/np.sqrt(np.where(enew>0,enew,1.))
            e=enew
        failed.append(initial-len(ids))
        chi[ids,panel+1]=s
        dark[ids,panel+1]=d
        E[ids,panel+1]=np.sqrt(np.maximum(e,0))
    failed[-1]+=np.sum(e<=0)
    ids=ids[e>0]
    assert sum(failed)+len(ids)==n
    sc=score(E[ids,6:0:-1],chi[ids,-1:]-chi[ids,6:0:-1])
    band=(dark[ids,-1]>=.6)&(dark[ids,-1]<=.8)
    H=67.4*E[ids,-2]
    obs=np.abs(H-71.33)<=8.4
    shape=sc<=control(k)
    passed=band&shape&obs
    joint=ids[passed]
    print('arm',b,'k',k,'n',n,'survive band shape CC all',len(ids),band.sum(),shape.sum(),obs.sum(),len(joint),'fail early later',failed[0],sum(failed[1:]))
    print('all-pass zero-based ids',*joint)
    if b>=0:print('NEC at sampled nodes survive joint',weak[ids].sum(),weak[joint].sum())
    if len(joint):
        print('pass median H.12 and D at z=2.33,.934,.51,.12,0',format(np.median(H[passed]),'.7g'),*[format(np.median(dark[joint,j]),'.7g') for j in (1,4,6,7,8)])
        print('min/max D(.51)-D(0)',*[format(f(dark[joint,6]-dark[joint,8]),'.7g') for f in (np.min,np.max)])
if __name__=='__main__':
    print('constant D H.12',format(67.4*np.sqrt(M(.12)+.69991),'.7g'))
    for k in [8,32,64,128]:
        print('k score',k,format(control(k),'.9g'))
        for b in [-1,0,.001,.03]:run(b,k,16384)
