"""Finite kination pulse. Python 3, inherited LAW-0245 units."""
from hot import Response, initial, model, evolve, mfit, hub, fluid, T0
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import norm

def show(*args):
    print(*(f'{a:.9g}' if isinstance(a, (float,np.floating)) else a for a in args),flush=True)

def tensors(width, state=None):
    # state(ell) supplies z, aH, z'/z and z''/z (conformal derivatives)
    def gr(l):return np.exp(-l),np.exp(2*l),np.exp(2*l),-np.exp(4*l)
    st=state or gr
    zi,_,ei,_=st(width)
    zf,_,ef,_=st(0.)
    show('duration bandwidth slope2',width,np.log(ei/ef),(zi*ei/(zf*ef))**2)
    def propagate(x,tol):
        k=x*ef
        def rhs(l,pair):
            _,h,_,pump=st(l)
            u,v=pair  # k*u/zf', u'/zf'
            return [-k*v/h,(k-pump/k)*u/h]
        init=np.array([np.sin(k/ei),np.cos(k/ei)])*(zi*ei/(zf*ef))
        sol=solve_ivp(rhs,(width,0),init,method='DOP853',rtol=tol,atol=tol/100)
        assert sol.success
        return sum(sol.y[:,-1]**2)
    ret=[]
    for x in [.01,.1,.5,1.,2.,10.,100.]:
        a,b=propagate(x,1e-11),propagate(x,1e-13)
        show('mode transfer',x,a,b)
        assert abs(a/b-1)<1e-7
        if width==0: assert abs(a-1)<1e-12
        ret.append(b)
    return np.array(ret)

def run(m):
    response=Response(model,m)
    yR,vR=evolve(response,initial(response)[:,:1],1,1e4)[:,0]
    rR=fluid(np.log(1e4/T0),1)[0]*response.unit*1e16
    show('mass yR vR rR',m,yR,vR,rR)
    for fraction in [1.,.5,.1,0.]:
        def K(l):return fraction*rR*np.exp(6*l)
        def density(l):return K(l)+(1-fraction)*rR*np.exp(4*l)
        def rhs(l,pair):
            y,v=pair
            h=hub(density(l),y,v)
            return [-v/h,3*v+(2*K(l)+y)/h]
        def solve(start,end,z,step=.002):
            s=solve_ivp(rhs,(start,end),z,method='DOP853',rtol=2e-12,atol=1e-16,
                        dense_output=True,max_step=step)
            assert s.success
            return s.sol
        def root(path):return brentq(lambda l:path(l)[1],0,.02,xtol=1e-15)
        path=solve(0,.02,[yR,vR])
        if fraction==0:
            show('null velocity at .02',path(.02)[1])
            assert path(.02)[1]<0
            continue
        width=root(path)
        if fraction==.5:
            ref=root(solve(0,.02,[yR,vR],.0002))
            show('refined width',ref)
            assert abs(width-ref)<1e-12
        y0=path(width)[0]
        def score(f):
            z=solve(width*f,0,[y0,0])(0)
            w=evolve(response,z[:,None],1,1e4,True,.01)
            w[0]-=response.i[1]
            return response.energy(response.evolve(w,False,.04),response.f)[0]
        central,minus,plus=[score(t) for t in (1.,.999,1.001)]
        show('frac L y0 integral score minus plus',fraction,width,y0,
             .8*rR*fraction*np.expm1(2.5*width),central,minus,plus)
        assert abs(central-1)<.001
        if fraction==1:
            assert abs(width-({mfit:.00127841899,20.:.000500707933}[m]))<1e-10
            if m!=mfit: continue
            show('Theta',np.exp(-2*width))
            def pump(l):
                y,v=path(l)
                a,p=np.exp(-l),1+y
                h=hub(density(l),y,v)
                return (a*np.sqrt(p),a*h,a*(h+v/(2*p)),
                        a*a*(y*y/(2*p)-K(l)/p-v*v/(4*p*p)))
            show('GR')
            gr=tensors(width)
            show('R2')
            modified=tensors(width,pump)
            assert max(abs(modified/gr-1))<.01

def compare():
    T,g,M=1e4,106.75,2.435e18
    redshift=2.348e-13/T*(3.91/g)**(1/3)
    f=redshift*np.sqrt(np.pi**2*g/90)*T**2/M/6.582119569e-25/(2*np.pi)
    amplitude=4.18e-5*g/3.38*(3.91/g)**(4/3)*.036*2.1e-9/24
    yr=365.25*86400
    pta=2*np.pi**2/3*(2.4e-15/yr/(1e5/3.0856775814913673e22))**2
    show('f_Hz amplitude LISA_gap PTA PTA_gap band_ratio',f,amplitude,2.1e-13/amplitude,pta,pta/amplitude,f*yr)
    for label,base,mean,sd in [('BBN+CMB',3.,2.898,.141),('P-ACT-LB',3.044,2.86,.13)]:
        upper=sd*norm.isf(.05*norm.sf((base-mean)/sd))+mean-base
        budget=5.6e-6*upper
        show(label,'upper integral conditional_Lmax',upper,budget,.5*np.log1p(budget/amplitude))
    for theta in [2e-16, (9.6e4/2.3e11)**2]:
        show('Theta L',theta,-.5*np.log(theta))
    width=.00127841899
    show('blue template integral short',amplitude*np.expm1(2*width))
    show('flat 60 logs',60*amplitude)

if __name__=='__main__':
    compare()
    tensors(0.)
    tensors(2.)
    for mass in [mfit,20.]:run(mass)
