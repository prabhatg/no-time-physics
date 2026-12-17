from math import pi,exp,sqrt,log,tanh
import ctypes as ct
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from opacity import coeff
lib=ct.CDLL(str(Path('kernel.so').resolve()))
kernel=lib.kernel
kernel.restype=None
kernel.argtypes=[ct.c_double]*5+[ct.c_int,ct.POINTER(ct.c_double)]
M=2.435e18; f=sqrt(M*.938272); g=106.75; B=pi*pi/30
m=9059.32;G=sqrt(f*m/sqrt(32))
def eos(base,states):
    t=np.geomspace(.001,500.,2400)
    p=np.geomspace(1e-5,50,500)[:,None]
    rho=base*B*t**4
    tr=t*0
    for mass,dof,sign in states:
        z=(mass/m)/t
        E=np.hypot(p,z)
        n=p**3*np.exp(-E)/(1+sign*np.exp(-E))
        rho+=dof*np.trapezoid(E*n,x=np.log(p),axis=0)*t**4/(2*pi*pi)
        tr+=dof*np.trapezoid(n/E,x=np.log(p),axis=0)*z**2*t**4/(2*pi*pi)
    tr[tr<rho*1e-100]=0
    fit=PchipInterpolator(np.log(rho),np.c_[np.log(t),tr/rho])
    def inv(u):
        if u<=rho[0]:return (max(u,0.)/(base*B))**.25,0.
        assert u<rho[-1]
        a,z=fit(log(u))
        return exp(a),u*z
    return inv
inv=eos(1,[(m,1,-1)])
def run(tag='DDQL',l=1100,h=1,c=.25,phase=1,fine=0,mc=60000):
    spec={'old':[],'D':[(60000,12,1)],'DL':[(60000,12,1),(l,8,1)],
      'DDQL':[(mc,36,1),(l,8,1),(37123000,12,1)],
      'DDUQQL':[(60000,60,1),(l,8,1),(8357000,24,1)]}
    spec['DDQLN']=spec['DDQL']+[(1555850,2,1)]
    bath=eos(g,spec[tag])
    scale=(G/m)**4
    H=G**2/(sqrt(3)*M);A=m**3/(32*pi*f*f)
    vals=(ct.c_double*2)()
    def rhs(N,y,info=False):
        D,V,U,I=y;R=exp(N);b=D*R;L=scale/R**4
        a,tr=inv(U*L);T,tv=bath(V*L)
        alpha=A/H*R*R/sqrt(max(1e-16,b+V+U))
        kernel(T,a,l/m,c,h,320 if fine else 160,vals)
        v,P=vals
        if T>0:P+=phase*T**3*32*pi*coeff(mc/(m*T),'trip',1.)*B*(T**4-a**4)
        ax=1/tanh(.25/max(a,1e-20))
        if info:return T*m,a*m,v,ax,tv/L,tr/L
        return np.array([-D*alpha*(ax+v),alpha*(v*b-P/L)+tv/L,alpha*(ax*b+P/L)+tr/L,b+(tv+tr)/L])
    def jac(N,y):
        u=rhs(N,y);J=np.zeros((4,4))
        for i in range(3):
            dy=max(abs(y[i]),1e-15)*2e-7
            yp=y.copy();yp[i]+=dy
            J[:,i]=(rhs(N,yp)-u)/dy
        return J
    stop=log(G/(B*g)**.25/80.)
    s=solve_ivp(rhs,[0,stop],[1,0,0,0],method='Radau',jac=jac,rtol=2e-8 if fine else 2e-6,atol=1e-15 if fine else 1e-13,max_step=.03 if fine else .06)
    assert s.success
    D,V,U,I=s.y
    T,a,v,ax,tv,tr=np.array([rhs(N,y,True) for N,y in zip(s.t,s.y.T)]).T
    err=np.max(abs(D*np.exp(s.t)+V+U-1-I)/(1+I))
    assert err<1.e-5 and min(s.y.flatten())>-1e-8 and abs(D[-1])<1.e-11
    # residual entropy correction to asymptotic high-g convention
    S=(4*V[-1]-tv[-1])*G/(3*T[-1]*exp(stop))
    V0=(.75*S)**(4/3)/(B*g)**(1/3)
    d=2.85792356*U[-1]/V0; shift=-log(V0)/4
    print(tag,l,h,c,phase,fine,mc,*['%.9g'%x for x in [T.max(),a.max(),T[-1],tv[-1],err,d,shift]],d<.1 and abs(shift+.08)<.05,flush=True)
    return d,shift
print('tag ML pL cL phase fine mc Tpeak Apeak Tend traceV err Delta shift gate')
for name in ('old','D','DL','DDQL','DDUQQL'):
    j=int('L' in name)
    a=run(name,h=j)
    if name=='DDQL':
        b=run(name,h=j,fine=1)
        assert max(abs(np.subtract(a,b)))<.001
        for t in [0,.5]:run(name,c=t)
        run(name,h=0)
        run(name,l=60000)
        for p in [.1,.01]:run(name,phase=p)
for mc in [30000,45000,90000,120000]:
    run(mc=mc)
for mc in [30000,45000,60000]:run(mc=mc,h=3)
for mc in [30000,45000,60000]:run('DDQLN',mc=mc)
for p in [.01,.1,10]:run('DDQLN',mc=45000,phase=p)
