import numpy as np,json
from functools import lru_cache
from scipy.integrate import cumulative_simpson,quad,solve_ivp
from scipy.optimize import minimize_scalar
from scipy.interpolate import CubicSpline
data=json.load(open('normal.json'))
z=np.array(data['z']);kind=np.array(data['kind']);Q=np.array(data['bao'])
Hyr=67400*31557600/3.085677581491367e22
d=(1.96*2.3-2.1)*1e-5
cap=d/(2-d)
@lru_cache(None)
def grid(N):
    x=np.linspace(0,1.25,4*N+1)
    return x,np.array(data[str(N)]),CubicSpline(x,np.eye(len(x)))(np.log1p(z))
def score(N,e,B,mode):
    x,M,A=grid(N)
    s=e/(1-e);n=3+2*s
    y=1/np.sqrt(1+B*np.expm1(n*x))
    t=cumulative_simpson(y*np.exp(x),x=x,initial=0)
    dm=A@t;dh=A@y
    m=np.where(kind=='DM_over_rs',dm,np.where(kind=='DH_over_rs',dh,(dm*dm*z*dh)**(1/3)))
    b=-(m@Q[0,1:])/(m@Q[1:,1:]@m)
    assert b>0
    r=np.r_[1,b*m]
    v=np.r_[1,0,5*np.log10(t[4::4]/np.expm1(x[4::4]))]
    u=np.r_[0,x[::4]/np.log(10)]
    k={'fixed':0.,'candle':7.5*s,'free':-(u@M@v)/(u@M@u)}[mode]
    v+=k*u
    sn=v@M@v;bao=r@Q@r
    return np.array([sn+bao,sn,bao,b,k,B,e])
def minimum(f,l,h):
    # Coarse grid plus bounded local refinement including endpoints.
    x=np.linspace(l,h,21)
    y=[f(v) for v in x]
    for i in range(1,len(x)-1):
        if y[i][0]<=min(y[i-1][0],y[i+1][0]):
            y.append(f(minimize_scalar(lambda v:f(v)[0],bounds=(x[i-1],x[i+1]),method='bounded',options={'xatol':2e-9}).x))
    return min(y,key=lambda a:a[0])
def fit(N,e,m,profile):
    f=lambda B:score(N,e,B,m)
    return minimum(f,.1,.5) if profile else f(.315)
def sky():
    print('Nsn Nbao',data['n'],len(z))
    print('mode B grid128 total SN BAO scale slope B epsilon deltaChi2 refinement')
    for mode in ['fixed','candle','free']:
        for profile in [False,True]:
            def pair(e):return np.array([fit(N,e,mode,profile) for N in [64,128]])
            base=pair(0)[:,0]
            for e in [0,1e-6,1e-5,cap,.01,.1,'opt','local']:
                if isinstance(e,str):
                    v=np.array([minimum(lambda t:fit(N,t,mode,profile),0,cap if e=='local' else .25) for N in [64,128]])
                else:v=pair(e)
                delta=v[:,0]-base
                print(mode,'fit' if profile else 'fix',e if isinstance(e,str) else 'grid',*('%.9f'%i for i in [*v[1],delta[1],delta[1]-delta[0]]))
def growth():
    print('eps a integral ode forceOmega lensOmega')
    B=.315
    for e in [0,1e-6,.01,.1]:
        n=3+2*e/(1-e)
        E=lambda a:np.sqrt(1-B+B*a**(-n))
        p=np.arange(1,5)/4
        D=np.array([E(a)*quad(lambda x:x**(-3)/E(x)**3,0,a,epsabs=1e-14)[0] for a in p])
        def deriv(t,x):
            v=B/(B+(1-B)*np.exp(n*t))
            return x[1],n*(n-2)*v*x[0]/2-(2-n*v/2)*x[1]
        u=solve_ivp(deriv,(-14,0),[1,n-2],t_eval=np.log(p),rtol=1e-11,atol=1e-13).y[0]
        assert max(abs(D/D[-1]-u/u[-1]))<1e-6
        for a,b,c in zip(p,D/D[-1],u/u[-1]):
            print(e,a,*('%.10f'%k for k in [b,c,n*(n-2)*B*a**(3-n)/3,n*(n-1)*B*a**(3-n)/6]))
def targets():
    print('Hyr CassiniEps LLR_s',Hyr,cap,(5+1.96*9.6)*1e-15/(2*Hyr))
    print('eps gamma-1 Gdot/G GWoverEM-1 rhoRatio-1 lensOverDynamic CassiniZ LLRZ')
    for e in [0,1e-6,cap,.01,.1]:
        s=e/(1-e);g=-2*e/(1+e);rate=-2*s*Hyr
        print(*('%.10g'%v for v in [e,g,rate,2**s-1,2**(-4*s)-1,1/(1+e),(g-2.1e-5)/2.3e-5,(rate+5e-15)/9.6e-15]))
if __name__=='__main__':targets();growth();sky()
