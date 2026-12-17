"""Coupled nonlinear Jordan-frame perturbative reheating."""
import numpy as np
from scipy.integrate import DOP853
from scipy.interpolate import CubicSpline
from heat import M, baryon, s0, family, run, out

m=5.43157422
C=3*M*M*(m*.001)**2
scale=1e36/C
cold=.12/.02237*baryon/s0
model=family('base')
T=np.linspace(140,170,4097)
rho,F,A,U,S=model(T).T
rho*=scale
F*=scale
slope=U*scale/(F-4*rho)
vac=(F-slope*rho)/(4-slope)
spline=CubicSpline(rho,F)
thermo=CubicSpline(rho,T)

def bath(b):
    return np.where(b<rho[0],F[0]+slope[0]*(b-rho[0]),
           np.where(b>rho[-1],F[-1]+slope[-1]*(b-rho[-1]),spline(b)))

def temp(b):
    res=thermo(b)
    for j,mask in [(0,b<rho[0]),(-1,b>rho[-1])]:
        a=slope[j]
        res[mask]=T[j]*(np.maximum(b[mask]-vac[j],0)/(rho[j]-vac[j]))**((1-a)/(4-a))
    return res

def hub(r,y,v):
    return (np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))

def evolve(grid,step,offset=None):
    tr,xi,matched=grid.T
    g=np.sqrt(np.pi**2/30*106.75*scale)*tr**2
    d0=(xi*g)**2
    b=np.full_like(d0,vac[0])
    y=d0+bath(b)
    a=1+y-3*d0*matched
    B=(1-slope[0])*g*d0*matched
    h=(B+np.sqrt(B**2+4*a*(d0+b+y*y/4)))/(2*a)
    v=-matched*(3*h+(1-slope[0])*g)*d0
    assert np.max(abs(h-hub(d0+b,y,v)))<1e-12
    if offset is not None:
        y,v=y+offset[0],v+offset[1]
    start=np.array([y,v,0*y,b])
    def unpack(x,z):
        y,v,N,b=z.reshape(4,-1)
        d=d0*np.exp(-g*x-3*N)
        h=hub(b+d,y,v)
        return y,v,b,d,h
    def ode(x,z):
        y,v,b,d,h=unpack(x,z)
        f=bath(b)
        return np.array([v,d+f-y-3*h*v,h,g*d-h*(4*b-f)]).ravel()
    def end(x,z):
        y,v,b,d,h=unpack(x,z)
        assert (b<rho[0]).all() and (b>vac[0]).all()
        f=bath(b)
        s=(4*b-f)*C/(3*temp(b)*1e9)
        drift=-(3*h+g)*d+slope[0]*(g*d-h*(4*b-f))
        q=y-d-f
        u=v-drift
        k=np.sqrt(4*cold*s/C)
        ratio=(q*q+u*u/(1+y))/(np.sqrt(1+y)*k*k)
        return temp(b),d/(b-vac[0]),ratio,q/k,u/k
    prev=b.copy()
    old=d0-b+vac[0]
    beq=np.zeros_like(b)
    bmax=b.copy()
    h0=hub(d0+b,y,v)
    hmax=h0.copy()
    z=start.ravel()
    for x0,x1 in [(0.,900.),(900.,1150.)]:
        sol=DOP853(ode,x0,z,x1,max_step=step,rtol=2e-10*step**2,atol=1e-17*step**2)
        while sol.status=='running':
            sol.step()
            _,_,b,d,h=unpack(sol.t,sol.y)
            diff=d-b+vac[0]
            take=(beq==0)&(diff<=0)
            beq[take]=prev[take]+(b[take]-prev[take])*old[take]/(old[take]-diff[take])
            old,prev=diff,b
            bmax=np.maximum(bmax,b)
            hmax=np.maximum(hmax,h)
        assert sol.status=='finished'
        z=sol.y
        if x0==0: early=end(x1,z)[2]
    assert np.min(beq)>vac[0]
    return np.column_stack([grid,m*g,h0,hmax,temp(bmax),*end(x1,z),early,start[0],start[1],temp(beq)])

if __name__=='__main__':
    out('control no_incoming',run(model,m)(140)*.02237/.12)
    out('empty_bath_residual',bath(np.array([vac[0]]))[0]-4*vac[0])
    out('GR m temp', (np.pi**2/30*106.75*scale)**(-.25))
    def allowed(r,x,w):
        gamma=np.sqrt(np.pi**2/30*106.75*scale)*r*r
        d=(x*gamma)**2
        y=d+4*vac[0]
        return 1+y-3*d*w > d+vac[0]+y*y/4+w*(1-slope[0])*d*gamma
    cases=np.array([[r,x,w] for x in (1,3,10) for r in range(170,2001,10)
                    for w in (0.,1.) if allowed(r,x,w)])
    fisher=np.array([[350.+e,3,0] for e in (-1,-.5,0,.5,1)])
    grid=np.vstack([cases,fisher])
    coarse=evolve(grid,.55)
    fine=evolve(grid,.275)
    out('TR xi moving Gamma_meV hi hmax Tmax Tend dfrac ratio qNorm uNorm early_ratio Y_i V_i Teq coarse_ratio coarse_Teq')
    for a,b in zip(fine,coarse): out(*a,b[9],b[15])
    for x in (1,3,10):
        for w in (0,1):
            sub=fine[:-5]
            mask=(sub[:,1]==x)&(sub[:,2]==w)
            good=mask&(sub[:,5]<1)&(sub[:,6]>170)&(sub[:,8]<.01)
            nominal=sub[good&(sub[:,3]*x<m)]
            out('nominal number minimum_ratio',len(nominal),nominal[:,9].min())
            rows=sub[good]
            out('xi moving N eligible min_T_R max_T_R minimum_ratio best_T_R pass',x,w,
                mask.sum(),good.sum(),rows[0,0],rows[-1,0],rows[:,9].min(),
                rows[np.argmin(rows[:,9]),0],(abs(rows[:,9]-1)<.1).sum())
    out('max Teq difference GeV',max(abs(coarse[:,15]-fine[:,15])))
    for j in [1,2]:
        D=(np.log(fine[-3+j,9])-np.log(fine[-3-j,9]))/j
        out('halfstep dlnE/dT fisher',j/2,D,(D/.01)**2)
    out('max convergence max late sensitivity',max(abs(coarse[:,9]/fine[:,9]-1)),max(abs(fine[:,12]/fine[:,9]-1)))
    assert max(abs(coarse[:,9]/fine[:,9]-1))<.02 and max(abs(fine[:,12]/fine[:,9]-1))<.02
