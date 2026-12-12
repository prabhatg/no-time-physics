"""Finite four-form boundary problem. Units Href, rho_ref and the unit comoving cell."""
from production import *
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
import mpmath as mp
h0=.674;T0=2.34865e-13;ai=1e-8;ac=.2
rb=.0224/h0**2;rr=4.18e-5/h0**2
class Universe:
    def __init__(self,R,D=0):
        self.R=R;self.D=D
        q,w=distribution(R,L,384)
        self.p=q*T0*(3.91/g)**(1/3)
        self.w=w*B['yield_factor']/h0**2
    def stress(self,a):
        a=np.asarray(a)
        k=self.p/a[...,None];E=np.hypot(k,m)
        mat=(rb+E@self.w)/a**3
        P=((k*k/E)@self.w)/(3*a**3)
        rad=(rr+self.D*ac**4*(a>=ac))/a**4
        false=self.D*(a<ac)
        return mat+rad+false,mat-3*P+4*false
    def boundary(self,V,Dbar,n):
        t,w=leggauss(n);t=(1+t)/2;w=w/2
        def evaluate(x,out=False):
            A,C=np.exp(x)
            lam=C-self.stress(A)[0]
            vol=tr=age=dist=0.
            for l,r in ((ai,ac),(ac,A)):
                z=np.log(r/l)
                a=r*np.exp(-z*t*t)
                rho,T=self.stress(a)
                dt=w*2*z*t/np.sqrt(rho+lam)
                vol+=dt@a**3
                tr+=dt@(a**3*T)
                age+=sum(dt)
                dist+=dt@(1/a)
            if out:return np.array([A,lam,vol,tr/vol/4+lam,age,dist,np.sqrt(C)])
            return [np.log(vol/V),tr/vol/4+lam-Dbar]
        res=least_squares(evaluate,np.log([.93,.7]),bounds=(np.log([.201,1.e-9]),np.log([5.,20.])),
           gtol=1e-13,ftol=1e-13,xtol=1e-13,max_nfev=200)
        state=evaluate(res.x,True)
        if max(abs(res.fun))>1e-8:print('failed',self.R,V,Dbar,res.fun,state)
        return state,res.fun
def direct(u,S):
    # Proper time, scale and integrated trace evolved without substituting their quadrature.
    A,lam=S[:2]
    def rhs(t,y):
        a=y[0];r,T=u.stress(a)
        return [a*sqrt(r+lam),a**3,a**3*(T/4+lam),1/a]
    def stop(t,y):return y[0]-A
    stop.terminal=True
    sol=solve_ivp(rhs,(0,3),[ai,0,0,0],events=stop,method='DOP853',first_step=1e-18,atol=1e-19,rtol=1e-11)
    _,v,c,d=sol.y[:,-1]
    err=np.array([v,c/v,sol.t[-1],d])-S[2:6]
    print('direct volume curvature age distance errors',err)
    assert sol.status==1 and max(abs(err))<1e-8
if __name__=='__main__':
    rows=[]
    cases=[(40,0,V,C) for V in (.2,.25,.3) for C in (0,.5,1,2)]
    cases += [(R,0,.25,1.) for R in (10,20,80)]+[(40,10,.25,1.)]
    for R,D,V,C in cases:
        u=Universe(R,D)
        a,e=u.boundary(V,C,72);b,f=u.boundary(V,C,144)
        err=max(abs(a-b))
        print('R transition V C',R,D,V,C,'solution',b,'refine',err,'residual',max(abs(f)))
        rows.append([R,D,V,C,*b,err,max(abs(f))])
        if (R,D,V,C)==(40,0,.25,1):
            ref=b;direct(u,b)
    np.savetxt('boundary.csv',rows,delimiter=',',comments='',fmt='%.13g',
      header='TR,transition,volume_input,R_input,a_end,constant,volume,R_average,age,comoving_range,H_end,refine,residual')
    mp.mp.dps=120
    critical=3*M**2*(h0*100*1.e3/3.085677581e22*6.582119569e-25)**2
    print('rho_ref GeV4',critical)
    # First compute the trace constraint with the added source, then add the shift to the Friedmann source.
    residual=mp.mpf(str(ref[1]));mean=1-residual
    for d in [0,10,-10,-h*h*v*v/8/critical]:
        shift=mp.mpf(str(d))
        bare=1-(mean+shift)
        H2=mp.mpf(str(ref[-1]))**2
        err=bare+shift-residual
        print('offset, bare constant, change in H2, fixed GR H2 at same a',d,mp.nstr(bare,13),mp.nstr(err,6),mp.nstr(H2+shift,12))
        assert abs(err)<1.e-8
    # A nonlinear coefficient sigma=lambda+epsilon lambda^2/2 fixes different flux data at same volume.
    for d in [0,10,-10]:
        print('nonlinear required flux V/(1+.01 bare)',d,.25/(1+.01*(ref[1]-d)))
