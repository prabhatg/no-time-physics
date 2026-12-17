"""Attack the fitted thermal release with a constant-trace material phase."""
from history import *
from scipy.optimize import brentq
target=.1200/.02237
Hstar=.013846945
def release(model,hstar,d,linear=False,kick=0,tol=2e-10,nu=801,eps=0):
    r0=hstar**2
    R0=model.C*r0
    T0,tau=model.p.trace(R0)
    F0=tau*r0
    y0,v0=F0,0.
    dt=0.
    cs2=np.array([1/3])
    Tad=T0
    rhi=r0
    Fhi=F0
    if d>0:
        u=np.linspace(0,1,nu)
        l=u*d
        s=log(R0)+l
        r=r0*np.exp(l)
        tau=model.p.maps(s)[:,1]
        grad=model.p.maps(s,1)[:,1]
        w=1-u if linear else (1-u)**2*(1+2*u)
        fp=w*(tau+grad)
        F=F0+cumulative_simpson(fp*r,x=l,initial=0.)
        assert max(F/r)<.01 and max(abs(fp))<.01
        if eps:
            # u is log density divided by the chosen width
            B=np.sin(pi*u)**4*np.cos(pi*u)
            Bl=pi/d*(4*np.sin(pi*u)**3*np.cos(pi*u)**2-np.sin(pi*u)**5)
            W=1/(4*r-F)+eps*B/(4*r)
            Wl=-(4-fp)*r/(4*r-F)**2+eps*(Bl-B)/(4*r)
            fp=4+Wl/(W**2*r)
            F=4*r-1/W
        cs2=(1-fp)/3
        assert min(F)>0 and np.max(F/r)<1 and min(cs2)>0 and max(cs2)<=1
        Tad=T0*exp(cumulative_simpson((1-fp)/(4-F/r),x=l,initial=0.)[-1])
        rhi,Fhi=r[-1],F[-1]
        fmap=CubicSpline(l,F)
        def rhs(l,vec):
            y,v,t=vec
            r=r0*exp(l)
            f=fmap(l)
            h=root(y,v,r)
            a=-1/((4-f/r)*h)
            return a*v,a*(f-y-3*h*v),a
        sol=solve_ivp(rhs,(d,0.),[Fhi,kick,0.],method='DOP853',rtol=tol,atol=tol*1e-10)
        assert sol.success
        y0,v0,dt=sol.y[:,-1]
    else:v0=kick
    rr=rhi-Fhi/4
    gUV=model.C*rr/((pi**2/30)*Tad**4)
    # entropy degrees of freedom on reconstructed SM curve at 10*T0
    x=log(T0/1e8)
    s10=brentq(lambda s:model.p.maps(s)[0]-x,log(R0),log(R0)+15)
    gSM=exp(s10)*(1-model.p.maps(s10)[1]/4)/((pi**2/30)*(10*T0)**4)
    fSM=exp(s10)*model.p.maps(s10)[1]/model.C
    s0=log(R0)
    slope=model.p.maps(s0)[1]+model.p.maps(s0,1)[1]
    sol,peak,top=model.solve(hstar,1/1200,[y0,v0],tol=tol)
    return np.array([hstar,d,dt,y0-F0,v0,*[model.cold(sol,t) for t in [400,800,1200]],
                     T0/1e9,Tad/1e9,(model.C*Fhi/4)**.25/1e9,gUV,gSM,Fhi/fSM,(1-slope)/3,peak,min(cs2),max(cs2)])
if __name__=='__main__':
    print('target',vals(target))
    print('h* width mDt Y*-F* V* ratio400 ratio800 ratio1200 T* Thi B^1/4[GeV] gUV gSM(10T*) Fhi/FSM(10T*) cs2* peak min_cs2_interpolated max_cs2_interpolated')
    for scale in [1.,.5,2.]:
        model=Model(.02,Plasma(scale=scale))
        for d in ([0,.01,.05,.1,.2,.4,1.] if scale==1 else [.1]):
            ans=release(model,Hstar,d)
            fine=release(model,Hstar,d,tol=1e-11,nu=1601)
            assert max(abs(ans[5:8]-fine[5:8])/(1e-6+1e-4*abs(fine[5:8])))<1
            print('smooth',scale,vals(*ans),flush=True)
            if d==0: assert abs(ans[6]/target-1)<1e-4
        if scale==1:
            print('linear',vals(*release(model,Hstar,.4,linear=True)))
