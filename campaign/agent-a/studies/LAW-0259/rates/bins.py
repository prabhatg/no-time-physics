"""Energy resolved prompt-resonance toy model. Units GeV, a(initial)=1."""
from math import pi, exp, sqrt, log
import os, sys
import numpy as np

from scipy.special import kn
sys.path.insert(0, os.path.abspath('../eos'))
os.chdir('../eos')
from eos import bath
M=2.435e18
m=10.7819495619
ga=m**3/(32*pi*1180484.28888**2)
B=2/3
C=pi**4/90
u0=pi**2/30
tr,T,E,_=bath()
def entropy(b):
    return (4*b-tr(b))/(3*T(b))

def run(h,P,spec,step=.02):
    n=round(P/h)
    i=np.arange(n)
    x=h*(i+.5)
    weight=C*h*x**3/(2*pi**2)
    # Convert from (i,j) to (i,i+j), with zeros for missing j.
    j=np.arange(2*n-1)-i[:,None]
    idx=np.clip(j,0,n-1)
    ok=(j>=0)&(j<n)
    total=h*(1+np.arange(2*n-1))
    prod=x[:,None]*x
    scale=h*np.sqrt(x[:,None]**2+x**2)
    f0=np.exp(-x)
    f0*=u0/(weight@f0)
    if spec!='gas':
        packet=(x<=.5) if spec=='soft' else (abs(x-5)<.5)
        unit=packet/(weight@packet)
        if spec=='count':
            low=(x>1)&(x<2)
            lo=low/(weight@low)
            nweight=weight/x
            frac=(nweight@(f0/u0-unit))/(nweight@(lo-unit))
            assert 0<frac<1
            unit=frac*lo+(1-frac)*unit
            assert abs(nweight@(u0*unit-f0))<1e-13
        f0=.75*f0+.25*u0*unit
    assert abs(weight@f0-u0)<1e-13
    peak=max(f0)
    b0=E(1.)
    V=np.r_[f0,b0,0.]
    def kernel(N,y,jac=False):
        a=exp(N)
        f=y[:n]
        b=y[n]/a**4
        t=T(b)
        H=sqrt((y[n]+weight@f)/3)/(M*a**2)
        coeff=2*m*ga*a*h/(C*x**2*H)
        # symmetric softened cell indicator
        z=np.clip(.5+(prod-(a*m/2)**2)/scale,0.,1.)
        w=z[i[:,None],idx]*ok
        den=w.sum(axis=0)
        den[den==0]=1.
        wf=w*f[idx]
        fv=np.exp(-total/(a*t))
        gain=(1-B)*fv+B*(f@wf)/den
        loss=z@f
        df=coeff*(w@gain-f*loss)
        if jac:
            mat=coeff[:,None]*(2*B*(w/den)@wf.T-z*f[:,None]-np.diag(loss))
            mat-=np.outer(df,weight)/(2*(weight@f+y[n]))
            db=coeff*(w@((1-B)*fv*total*T(b,1)/(t*t*a**5)))-df/(2*(weight@f+y[n]))
            J=np.zeros((n+2,n+2))
            J[:n,:n]=mat
            J[:n,n]=db
            J[n,:]=-weight@J[:n,:]
            J[n,n]+=tr(b,1)
            J[n+1,n]=tr(b,1)
            return J
        return np.r_[df,a**4*tr(b)-weight@df,a**4*tr(b)]
    # Independent integrated dilute normalization check (collisionless input).
    w0=np.clip(.5+(prod-(m/2)**2)/scale,0.,1.)
    rel=2*h*h*((x*np.exp(-x))@w0@np.exp(-x))/(m*m*kn(2,m))-1
    stop=log(2*P/m)+.01
    y=V.copy()
    N=0.
    dt=1.e-8
    err=0.
    while N<stop:
        dt=min(dt*1.8,step,stop-N)
        N+=dt
        old=y.copy()
        for it in range(15):
            r=old+dt*kernel(N,y)-y
            J=np.eye(n+2)-dt*kernel(N,y,True)
            delta=np.linalg.solve(J,r)
            y+=delta
            if abs(delta/(abs(y)+1e-13)).max()<1e-7:break
        else: raise RuntimeError((N,it))
        assert min(y[:n])>=-1e-11
        peak=max(peak,max(y[:n]))
        err=max(err,abs(y[n]+weight@y[:n]-y[n+1]-b0-u0)/(u0+b0))
    f=y[:n]
    a=exp(stop)
    b=y[n]/a**4
    af=(entropy(b)/entropy(E(.01)))**(1/3)*a
    dN=4/7*(weight@f)/u0/(.01*af)**4
    assert err<1e-6 and min(f)>-1e-11 and abs(rel)<.01 and T(b)>.01
    print('%s %.4f %d %.4f %.7f %.6f %.5f %.5f %.2g %.2g %.2g'%(spec,h,P,step,dN,
          weight@f/u0,(weight*(x<1))@f/u0,(weight*(x>4))@f/u0,rel,err,peak),flush=True)
    return dN
print('shape dx cutoff dNstep dN angularU softU hardU kernelRel ledgerRel peakf')
A=[]
for h,P,step in [(.25,20,.02),(.125,20,.02),(.125,24,.02),(.125,20,.01)]:
    A.append([run(h,P,s,step) for s in ('gas','soft','hard','count')])
A=np.array(A)
print('spread %.7f mesh %.7f'%((A[-1,1]-A[-1,0]),abs(A-A[-1]).max()))
