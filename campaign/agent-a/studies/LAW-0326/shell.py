"""Double-null link samples, radial constraints and independent mass reconstruction."""
from flint import arb,ctx
from scipy.integrate import solve_ivp,quad
import numpy as np
from math import pi,log,sqrt
import contextlib,io
from matter import test,setup
with contextlib.redirect_stdout(io.StringIO()):
    gap=test(6,setup)
def propagate(e,Q,L,n,radii):
    # anchor on the innermost ray at v=0. Integrate rF radially to all others.
    a=radii[0];z0=a-2-L*a**3/3
    out=[];links=[]
    for s,Qx,z in [(-1,0,z0),(1,Q,z0-2*e+Q**2/a)]:
        zval=z+np.array([quad(lambda b:1-Qx**2/b**2-L*b**2,a,b,epsabs=1e-13)[0] for b in radii])
        def rhs(v,x):
            r,z,A=x.reshape(3,-1)
            U=1-(Qx/r)**2-L*r*r
            f=z/r
            return np.r_[f/2,U*f/2,-A*(U-f)/(2*r)]
        v=np.linspace(0,s*.5,n+1)
        sol=solve_ivp(rhs,(0,s*.5),np.r_[radii,zval,np.ones_like(radii)],t_eval=v,method='DOP853',rtol=3e-14,atol=2e-15)
        rad,_,A=sol.y.reshape(3,len(radii),-1)
        phi=rad**2
        # Reader receives phi on outgoing null links and v. One-sided fourth order slopes at shell.
        r=np.sqrt(phi);h=v[1]
        der=(-25*r[:,0]+48*r[:,1]-36*r[:,2]+16*r[:,3]-3*r[:,4])/(12*h)
        grad=(r[:,:-4]-8*r[:,1:-3]+8*r[:,3:-1]-r[:,4:])/(12*h)
        rr=np.column_stack((r[:,0],r[:,2:-2]))
        F=2*np.column_stack((der,grad))
        raw=rr*(1-F)/2
        mass=raw+Qx**2/(2*rr)-L*rr**3/6
        out.append((mass,raw,der))
        err=abs(A[:,:-1:1][:,2:-1]*grad-der[:,None]).max()
        if Qx==L==0 and np.all(radii>3):
            M=1+(s==1)*e
            testv=2*(r[:,-1]-r[:,0])+4*M*np.log((r[:,-1]-2*M)/(r[:,0]-2*M))
            assert abs(testv-v[-1]).max()<1e-11
        if e==.1 and Q==.4 and L>0 and n==128:
            links.extend(np.c_[np.full_like(v,i),v,phi[i],A[i]] for i in range(len(r)))
    if links:np.savetxt('links.dat',np.vstack(links),fmt='%.15g')
    (m0,b0,d0),(m1,b1,d1)=out
    step=m1[:,0]-m0[:,0]
    jump=d1-d0
    u=e-Q**2/(2*radii)
    errors=[abs(m0-1).max(),abs(m1-1-e).max(),abs(step-e).max(),abs(jump+u/radii).max(),err]
    print('shell',e,Q,L,n,'first raw corrected slope',b1[0,0]-b0[0,0],step[0],jump[0],'maxerr',max(errors))
    if n>=64:assert max(errors)<1e-8
    return d0,d1
if __name__=='__main__':
    for n in [16,32,64,128]:
        for Q,L in [(0,0),(.4,0),(.4,.0003)]:
            for e in [.1,0,-.1,.1+.05,.01*gap]:
                propagate(e,Q,L,n,np.array([6.,8.,10.,12.]))
    p,q=propagate(.1,0,0,128,np.array([2.1]))
    assert p[0]>0>q[0]
    # Algebraic ideal jump certified separately, without claiming ODE error enclosures.
    ctx.prec=160
    for r in [arb(6),arb(8),arb(10),arb(12)]:
        for charge in [arb(0),arb(2)/5]:
            L=arb(3)/10000
            z=r-2-L*r**3/3
            for e in [arb(1)/10,arb(0),-arb(1)/10,arb(3)/20]:
                z2=z-2*e+charge**2/r
                dm=(r-z2)/2+charge**2/(2*r)-(r-z)/2
                assert abs(dm-e)<arb('1e-42')
                print('Arb r Q net enclosed',*[x.str(15) for x in [r,charge,e,dm]])
    R=10.
    for mu in (1.,.01*gap):
        mass=mu*sqrt(1-2/R)-mu*mu/(2*R)
        assert abs(sqrt(1-2/R)-sqrt(1-2*(1+mass)/R)-mu/R)<1e-12
        print('timelike rest ADM',mu,mass)
    H=sqrt(8*pi*.0001/3)
    print('H horizon at density .0001',H,1/H)
    for e in [0,.1,-.1]:
        M=1+e
        dist=quad(lambda r:1/sqrt(1-2*M/r),6,12)[0]
        print('e radial distance two areal radii ratio',e,dist,12/6)
    a=np.loadtxt('patch.dat')[:,-1]
    print('S before after increment records nats',4*pi,4*pi*1.1**2,4*pi*.21,-a@np.log(a))
    # Secondary conditional comparison. Four interior registers transported with the front.
    hits=np.loadtxt('patch.dat')[:,:4].sum(axis=1)
    flag=(2*(1+.1*hits)>2.1)
    b=a[flag]/a[flag].sum()
    dS=4*pi*((1+.1*hits[flag])**2-1)
    print('cross probability conditional Shannon mean horizon delta',a[flag].sum(),-b@np.log(b),b@dS)
