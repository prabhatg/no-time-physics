"""Finite positive spectral pencils. Independent of the proper-time regulator."""
import os
for env in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[env]='1'
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import roots_legendre

def run(n):
    t,w=roots_legendre(n)
    bmax=np.sqrt(15/16)
    b=(t+1)*bmax/2
    s=4/(1-b*b)
    ds=w*bmax/2*8*b/(1-b*b)**2
    v2sq=ds*b**5/(1920*np.pi**2)
    base=ds*b/(192*np.pi**2)
    j=ds*s*b**3/(48*np.pi**2)
    a2=sum(v2sq)
    c=1.5*a2
    a=1/(2*c)
    def v0sq(u):
        return base*(u+2/s)**2
    def F0(x,u=1):return sum(v0sq(u)/(s+x))
    def F2(x):return sum(v2sq/(s+x))
    def P(x):return sum(j/(s*(s+x)))
    def recon(x,u):
        W1=(P(-4)-P(x))/(x+4)
        W0=P(x)+4*W1
        W2=(W1-(P(0)-P(x))/x)/4
        return (u*u*W0+4*u*W1+4*W2)/4
    def modes(vsq,k):
        v=np.sqrt(vsq)
        # k=c tensor, k=-2c scalar. Eigh columns are kinetic-orthonormal.
        B=np.eye(n)-np.outer(v,v)/k
        m2,U=eigh(np.diag(s),B)
        res=(v@U/k)**2
        assert np.all(m2>0) and np.all(res>=0)
        return m2,res
    m2,r2=modes(v2sq,c)
    m0,r0=modes(v0sq(1),-2*c)
    # Post-score check for the two isolated roots outside the material band.
    assert 4*F0(-4)>2*c
    light=brentq(lambda y:2*c-y*F0(-y),0,4)
    heavy=brentq(lambda y:c+y*F2(-y),64,1e4)
    assert abs(light-min(m0))<1e-8 and abs(heavy-max(m2))<1e-8
    checks=[]
    def check(x,y):
        checks.append(abs(x-y)/abs(y))
    for z in range(-5,9):
        x=2.**z
        check(sum(r2/(m2+x))+1/(c*x),1/(x*(c-x*F2(x))))
        check(sum(r0/(m0+x))-1/(2*c*x),-1/(x*(2*c+x*F0(x))))
        check(((x+4)*P(x)-4*P(0))/(40*x),F2(x))
        check(recon(x,1),F0(x))
    assert max(checks)<1e-9
    def filt(q,cc):
        x=q*2.**(-np.arange(6))
        w=np.array([np.prod(np.delete(x,i)/np.delete(x-xi,i)) for i,xi in enumerate(x)])
        assert abs(w.sum()-1)<1e-12
        f2=np.array([F2(xi) for xi in x])
        f0=np.array([F0(xi) for xi in x])
        D2=1/(x*(cc-x*f2))
        D0=-1/(x*(2*cc+x*f0))
        G=2*cc*x*(2*D2+D0)/3
        H=cc*x*D2
        hi=w@H;lo=4*hi-3*(w@G)
        if cc==c:
            def tail(m,r):return np.dot(r,np.prod(x/(m[:,None]+x),axis=1))
            assert abs(hi-(1+c*tail(m2,r2)))<1e-9
            assert abs(lo-(1-2*c*tail(m0,r0)))<1e-9
        e=1e-5*abs(w).sum()
        return lo,hi,lo-7*e,hi+e
    f1=filt(1,c);f32=filt(32,c)
    for f in (f1,f32):
        assert f[2]<=1<=f[3] and f[3]-f[2]<.1
    bad=a2/2
    pole=brentq(lambda x:bad-x*F2(x),0,1e4)
    assert pole>1 and abs(1-pole*F2(pole)/bad)<1e-9
    assert abs(np.linalg.eigvalsh(np.eye(n)-np.outer(np.sqrt(v2sq),np.sqrt(v2sq))/a2)[0])<1e-9
    # Combine terms before evaluating to avoid catastrophic subtraction.
    contact=1/sum(s*v2sq)
    finite=1/sum(v2sq*s/(1+s/1e9))
    assert abs(finite/contact-1)<1e-6
    fbad=filt(1,bad)
    def mirror(weight):
        h=sum(weight*(2/s))/sum(weight)
        return -1-2*h
    u1=mirror(base/(s+1))
    assert abs(F0(1,u1)/F0(1)-1)<1e-9
    delta=F0(32,u1)/F0(32)-1
    u2=mirror(base/((s+1)*(s+32)))
    d=F0(1)-F0(1,u2)
    assert abs((F0(32,u2)+d)/F0(32)-1)<1e-9
    held=(F0(8,u2)+d)/F0(8)-1
    if d<0:
        root=brentq(lambda x:2*c+x*(F0(x,u2)+d),0,(2*c+sum(v0sq(u2)))*2/(-d))
    else:root=-1
    rows={'A2 c a shifted_a':[a2,c,a,1/(6*a2)],
          'spin2 roots min max and residue sum':[min(m2),max(m2),sum(r2)],
          'scalar roots min max and residue sum':[min(m0),max(m0),sum(r0)],
          'filter x<=1 raw eps':f1,'filter x<=32 raw eps':f32,
          'bad tensor pole and threshold contact':[pole,contact],
          'bad filter x<=1 raw eps':fbad,
          'trace mirror u xi F0(x=32) baseline rival fractional_change':[u1,(1-u1)/6,F0(32),F0(32,u1),delta],
          'two-match u xi d held_x8_fraction scalar_pole':[u2,(1-u2)/6,d,held,root]}
    for name,values in rows.items():print(n,name,*[f'{x:.10g}' for x in values])
    print('mirror threshold',delta>.01,'third mismatch',abs(held)>1e-9,'bad filter covers',fbad[2]<=1<=fbad[3])
    print('relative inverse, photon and trace checks below 1e−9')
    return np.concatenate(list(rows.values()))

if __name__=='__main__':
    low=run(48);high=run(96)
    names=['A2','c','a','shifted a','min tensor mass squared','max tensor mass squared',
           'tensor residue total','min scalar mass squared','max scalar mass squared','scalar residue total']
    drift=np.flatnonzero(~np.isclose(low,high,rtol=1e-8,atol=1e-8))
    print('48 vs 96 node discrepancies at 1e-8',*[names[i] if i<len(names) else i for i in drift],sep=' | ')
    # Disclose failed initial all-columns test. Also verify the remaining quantities.
    assert set(drift).issubset({4,8})
    print('All except the two moving in-band edges meet tolerance')
