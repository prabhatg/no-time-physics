from math import pi,exp,sqrt,log
import numpy as np
from scipy.special import k1,roots_laguerre
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
g=106.75
h=pi*sqrt(g/90)
f2=2.435e18*.938272
alpha=.06
gs=4*pi*alpha
p0=gs**3*log(2.25/gs)/(64*pi**5)
free=43/7*(10.75/g)**(1/3)
m=6000.
def table(n):
    # f² <Γ>/T³
    x,w=roots_laguerre(n)
    q=np.geomspace(1e-3,60,800)
    ans=[]
    for r in q:
        u=x+2*r
        a=(r/u)**2
        b=np.sqrt(1-4*a)
        aa=36*u**4*b*k1(u)*(gs/(9*pi))*a*np.arctanh(b)
        t=x+r
        a=(r/t)**2
        cg=192*t**4*(1-a)*k1(t)*(gs/(192*pi))*a*(4*a-a*a-3-2*np.log(a))
        ans.append((w*np.exp(x))@(aa+cg)/(16*pi**2))
    interp=PchipInterpolator(np.log(q),np.log(ans))
    return lambda z:exp(float(interp(log(max(z,.001))))) if z<60 else 0.
def coeff(z,mode,scale):
    if mode=='glu':return p0
    if mode=='off':return 0.
    return p0*z**4/(1+z**4)+scale*Q(z)
def run(mode,T0,U,W,soft=False,dt=.05,m=6000.,scale=1.,verbose=True):
    # U,W are releasable fractions in axions and mirror.
    y0=g*U
    def r(x):
        u=1/max(x,.001)
        return 1-exp(-u)*(1+u+u**2/2+u**3/6)
    eps=.01 if soft else 1.
    hard=(1-eps*r(1))/(1-r(1))
    Y=[W**.25,y0 if soft else y0*r(1),0 if soft else y0*(1-r(1)),0,0]
    def ode(N,y):
        T=T0*exp(-N)
        w,s,b,_,_=y
        v=max(1-w**4-(s+b)/g,1e-15)**.25
        def d(x):
            L=T*coeff(m/(x*T),mode,scale)/(.938272*h)
            return L*eps*(r(x)*x**4-s),L*hard*((1-r(x))*x**4-b),L*x**3
        ds,db,k=d(w)
        a,c,l=d(v)
        return [-(ds+db)/(4*g),ds*w**3+a*v**3,db*w**3+c*v**3,k,l]
    sol=solve_ivp(ode,[0,log(T0/200)],Y,rtol=2e-9,atol=1e-12,max_step=dt,method='LSODA')
    assert sol.success and sol.y[:3].min()>-1e-11
    w,s,b,kw,kv=sol.y[:,-1]
    Wf=w**4
    Uf=(s+b)/g
    V=1-Uf-Wf
    ne=(free*Uf+7.4472*Wf)/V
    if verbose: print(mode, *(f'{z:.6g}' for z in (scale,T0,U,W,soft,dt,kv,kw,V,Uf,Wf,ne)))
    return ne
Q=table(128)
def predict(T0,V,W,mass=6000.,scale=1.,soft=False):
    return run('trip',T0,1-V-W,W,soft,.05,mass,scale,False)

if __name__=='__main__':
    print('rateFactor',format(p0,'.7g'))
    print('mode multiplier Tsum axion mirror soft step tauVis tauMir Vfinal Afinal Mfinal deltaN')
    scale=1
    A=[]
    for n,dt in [(64,.05),(128,.025)]:
        Q=table(n)
        print(n,'triplet',*(f'{Q(z):.7g}' for z in (.01,.1,1,2,10)))
        A.append([run('trip',t,.01,w,dt=dt) for t in (1e5,6e5) for w in (1e-6,.0001,.01)])
    print('refine',format(max(abs(np.diff(A,axis=0)[0])),'.4g'))
    for mode in ['off','glu','trip']:
        for c in [1,5]:
            z=4*alpha**2/pi**2
            U=1/(1+2*z+c*c/2)
            T=sqrt(3.195533e-9/U*2.435e18/h)
            for soft in [False,True]:run(mode,T,U,U*z,soft)
        for u,w in [(0,1e-6),(.01,.0001),(.1,.001),(1/(2*g+1),g/(2*g+1))]:
            run(mode,6e5,u,w)
    for scale in [.01,.1,1,3]:
        for w in [1e-12,1e-6,.001]:run('trip',6e5,.01,w,scale=scale)
        run('trip',6e5,.01,.0001,True,scale=scale)
    for mass,T0,V,W in [(6000.,3e5,.99616809,9.9136e-6),(90000.,4e5,.99,.0001)]:
        print('carrier',mass)
        for scale in [.1,1.]:
            for soft in [False,True]:
                run('trip',T0,1-V-W,W,soft,m=mass,scale=scale)
